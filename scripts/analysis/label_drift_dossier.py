"""Per-bug dossier of pre-fix vs post-fix label drift for one artifacts root.

Reads only saved artifacts (no LLM calls, no Defects4J). For every bug that has a scientific-open
classification in both evidence modes, it collects the labels, the loop's turn-1 and final leading/rival
types, the predicted fix, the reasons, the rejected alternatives, few-open labels, and simple patch
features from the post-fix context.json `fix_diff`. Then it prints the summary counts used in
docs/label_drift_analysis_2026-12.md.

Keyword features ("mentions a check", "patch adds a condition") are crude regex matches meant to point at
bugs worth reading, not measurements.

Usage:
    python scripts/analysis/label_drift_dossier.py [--root .dist/study/artifacts_v3] [--out dossier.json]
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import re

CHECK_WORDS = re.compile(r"\b(check|guard|validat\w*|condition\w*|null|bounds?|verif\w+|if\b)", re.I)


def patch_features(diff: str) -> dict:
    lines = diff.splitlines()
    added = [l[1:] for l in lines if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:] for l in lines if l.startswith("-") and not l.startswith("---")]
    joined = " ".join(added)
    return {
        "n_added": len(added),
        "n_removed": len(removed),
        "adds_condition": bool(re.search(r"\bif\s*\(|\?\s|&&|\|\|", joined)),
        "adds_null_compare": bool(re.search(r"[!=]=\s*null|null\s*[!=]=", joined)),
        "adds_return_or_throw": bool(re.search(r"\breturn\b|\bthrow\b", joined)),
    }


def load(path: str):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def build(root: str) -> list[dict]:
    rows = []
    for pre_path in sorted(glob.glob(os.path.join(root, "prefix", "*_prefix", "classification.scientific-open.json"))):
        bug = os.path.basename(os.path.dirname(pre_path))[: -len("_prefix")]
        post_dir = os.path.join(root, "postfix", f"{bug}_postfix")
        pre = load(pre_path)
        post = load(os.path.join(post_dir, "classification.scientific-open.json"))
        ctx = load(os.path.join(post_dir, "context.json"))
        if not (pre and post and ctx):
            continue
        few_pre = load(os.path.join(root, "prefix", f"{bug}_prefix", "classification.few-open.json")) or {}
        few_post = load(os.path.join(post_dir, "classification.few-open.json")) or {}
        turns = pre.get("turns") or []
        alts = pre.get("alternative_types") or []
        row = {
            "bug": bug,
            "sci_pre": pre.get("odc_type"),
            "sci_post": post.get("odc_type"),
            "few_pre": few_pre.get("odc_type"),
            "few_post": few_post.get("odc_type"),
            "turns": len(turns),
            "gate_rejections": pre.get("gate_rejections"),
            "termination": pre.get("termination_reason"),
            "lead_turn1": turns[0].get("leading_type") if turns else None,
            "lead_final": turns[-1].get("leading_type") if turns else None,
            "rival_final": turns[-1].get("rival_type") if turns else None,
            "post_lead_turn1": (post.get("turns") or [{}])[0].get("leading_type"),
            "last_prediction_mentions_check": bool(CHECK_WORDS.search((turns[-1].get("prediction") or "") if turns else "")),
            "checking_rejected_reason": next((a.get("why_not_primary", "") for a in alts if a.get("type") == "Checking"), ""),
            "pre_predicted_fix": pre.get("predicted_fix", ""),
            "post_predicted_fix": post.get("predicted_fix", ""),
            "pre_reasoning": pre.get("reasoning_summary", ""),
            "post_reasoning": post.get("reasoning_summary", ""),
            "fix_diff": ctx.get("fix_diff", ""),
        }
        row.update(patch_features(row["fix_diff"]))
        rows.append(row)
    return rows


def pct(x: int, n: int) -> str:
    return f"{x}/{n} ({100 * x / n:.0f}%)" if n else "0/0"


def summarize(rows: list[dict]) -> None:
    n = len(rows)
    flips = collections.Counter((r["sci_pre"], r["sci_post"]) for r in rows if r["sci_pre"] != r["sci_post"])
    print(f"bugs with both scientific-open runs: {n}; label changed: {sum(flips.values())}")
    for (a, b), c in flips.most_common():
        print(f"  {c:3d}  {a} -> {b}")
    print("turn-1 leading type == final pre-fix label:", pct(sum(r["lead_turn1"] == r["sci_pre"] for r in rows), n))
    print("post-fix turn-1 leading type == final post-fix label:", pct(sum(r["post_lead_turn1"] == r["sci_post"] for r in rows), n))
    print("scientific turn-1 leading type == few-open pre-fix label:", pct(sum(r["lead_turn1"] == r["few_pre"] for r in rows), n))
    groups = collections.defaultdict(list)
    for r in rows:
        groups[(r["sci_pre"], r["sci_post"])].append(r)
    am, ck = "Algorithm/Method", "Checking"
    for key in [(am, ck), (am, am), (ck, ck), (ck, am)]:
        g = groups.get(key, [])
        m = len(g)
        if not m:
            continue
        print(f"{key[0]} -> {key[1]} ({m} bugs)")
        print("  patch adds a condition:", pct(sum(r["adds_condition"] for r in g), m))
        print("  Checking was the final rival:", pct(sum(r["rival_final"] == ck for r in g), m))
        print("  last prediction mentions a check:", pct(sum(r["last_prediction_mentions_check"] for r in g), m))
    few = collections.Counter((r["few_pre"], r["few_post"]) for r in groups.get((am, ck), []))
    print("few-open pre -> post on the scientific Algorithm/Method -> Checking bugs:", few.most_common())


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=".dist/study/artifacts_v3")
    ap.add_argument("--out", default=None, help="optional path for the per-bug JSON dossier")
    args = ap.parse_args()
    rows = build(args.root)
    summarize(rows)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=1)
        print("dossier written to", args.out)


if __name__ == "__main__":
    main()
