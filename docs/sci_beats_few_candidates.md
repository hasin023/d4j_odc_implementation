# Candidates: bugs where scientific beats few (v3.1)

Generated 2026-12-04 from `.dist/study/artifacts_v3` (prompt `v3.1-2026-10-07`, `gemini-3.1-flash-lite`) for the Sept 17
action item "2 bugs where scientific is winning over few shot". No judgment yet: this only lists where the
numbers point; picking the 2 and explaining them needs reading the transcripts.

**Rule.** Scientific pre-fix gives the same type as scientific post-fix (the fix-informed reference), and few
pre-fix gives a different type. "Few post agrees" = few-shot also gives the reference type once it sees the fix,
so both strategies agree on the reference: those rows are the strongest candidates and are listed first.
The post-fix label is a reference, not ground truth; "Manual" is filled only for the 13 pilot bugs.

**Count:** 42 bugs; 35 of them with few post-fix agreeing.

**The other direction, for balance:** few pre-fix matches its own post-fix label while scientific pre-fix
differs on 26 bugs (19 with scientific post-fix agreeing). All four cells agree on 233 of 410. So scientific wins
more of these disagreements (35 vs 19 when both strategies agree on the reference), but not all of them; the
supervisor should see both numbers, not only the 2 showcase bugs.

| Bug | Reference (sci post) | Few pre-fix | Few post agrees | Sci calls | Probes | Gate passed | Ended | Manual |
|---|---|---|---|---|---|---|---|---|
| Chart_16 | Assignment/Initialization | Checking | yes | 7 | 1 | True | concluded |  |
| Chart_24 | Algorithm/Method | Checking | yes | 3 | 1 | True | concluded |  |
| Chart_3 | Assignment/Initialization | Algorithm/Method | yes | 2 | 1 | True | concluded |  |
| Chart_6 | Algorithm/Method | Relationship | yes | 5 | 4 | True | concluded |  |
| Closure_12 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Closure_127 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Closure_138 | Algorithm/Method | Checking | yes | 5 | 4 | True | concluded |  |
| Closure_140 | Algorithm/Method | Checking | yes | 3 | 2 | True | concluded |  |
| Closure_148 | Algorithm/Method | Function/Class/Object | yes | 8 | 7 | False | forced_max_turns |  |
| Closure_155 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Closure_160 | Algorithm/Method | Interface/O-O Messages | yes | 4 | 3 | True | concluded |  |
| Closure_169 | Algorithm/Method | Relationship | yes | 3 | 2 | True | concluded |  |
| Closure_174 | Algorithm/Method | Checking | yes | 4 | 3 | True | concluded |  |
| Closure_3 | Checking | Algorithm/Method | yes | 4 | 3 | True | concluded |  |
| Closure_43 | Algorithm/Method | Relationship | yes | 5 | 3 | True | concluded |  |
| Closure_72 | Algorithm/Method | Checking | yes | 6 | 5 | True | concluded |  |
| Closure_8 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Lang_23 | Algorithm/Method | Function/Class/Object | yes | 2 | 1 | True | concluded |  |
| Lang_24 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Lang_36 | Checking | Algorithm/Method | yes | 3 | 2 | True | concluded |  |
| Lang_5 | Algorithm/Method | Checking | yes | 2 | 1 | True | concluded |  |
| Lang_61 | Algorithm/Method | Checking | yes | 4 | 3 | True | concluded |  |
| Math_104 | Assignment/Initialization | Algorithm/Method | yes | 3 | 2 | True | concluded | Assignment/Initialization |
| Math_32 | Checking | Algorithm/Method | yes | 8 | 1 | False | forced_max_turns |  |
| Math_49 | Algorithm/Method | Timing/Serialization | yes | 2 | 1 | True | concluded |  |
| Math_58 | Algorithm/Method | Checking | yes | 4 | 3 | True | concluded |  |
| Mockito_17 | Algorithm/Method | Function/Class/Object | yes | 2 | 1 | True | concluded |  |
| Mockito_18 | Algorithm/Method | Checking | yes | 2 | 1 | True | concluded |  |
| Mockito_20 | Algorithm/Method | Function/Class/Object | yes | 2 | 1 | True | concluded |  |
| Mockito_22 | Checking | Interface/O-O Messages | yes | 2 | 1 | True | concluded |  |
| Mockito_27 | Algorithm/Method | Assignment/Initialization | yes | 4 | 3 | True | concluded |  |
| Mockito_33 | Algorithm/Method | Interface/O-O Messages | yes | 3 | 2 | True | concluded |  |
| Time_18 | Algorithm/Method | Checking | yes | 2 | 1 | True | concluded |  |
| Time_6 | Algorithm/Method | Checking | yes | 2 | 1 | True | concluded |  |
| Time_7 | Algorithm/Method | Checking | yes | 2 | 1 | True | concluded |  |
| Chart_12 | Algorithm/Method | Interface/O-O Messages | no | 3 | 2 | True | concluded |  |
| Closure_126 | Algorithm/Method | Checking | no | 4 | 3 | True | concluded |  |
| Closure_134 | Relationship | Algorithm/Method | no | 4 | 2 | True | concluded |  |
| Closure_163 | Relationship | Algorithm/Method | no | 3 | 2 | True | concluded |  |
| Closure_94 | Checking | Algorithm/Method | no | 5 | 4 | True | concluded |  |
| Lang_27 | Algorithm/Method | Checking | no | 2 | 1 | True | concluded |  |
| Math_81 | Checking | Algorithm/Method | no | 2 | 1 | True | concluded |  |
