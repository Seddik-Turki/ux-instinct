# Routing study · local prose and chat

The endpoint is the presence of the explicit remote Send reminder in the compact automatic response. Each negative case still has chat, so it can receive general UX advice. The secondary history column records a separate scope instruction. Neither checks generated behavior. All prompts are synthetic.

| Script | Relevant / comparison prompts | First run, relevant hits | Candidate 2.17.79, relevant hits |
|---|---:|---:|---:|
| scope.py | 72 / 144 | 22 with 2.17.76 | 72 |
| holdout.py | 32 / 32 | 0 with 2.17.77 | 32 |
| unseen.py | 24 / 24 | 3 with 2.17.78 | 24 |
| blind.py | 10 / 10 | 2 with 2.17.76 | 6 |

The first three sets informed development. The last set was written after freezing the 2.17.79 hash. All 10 positive cases got some guidance, eight got field-scoped history and six got remote Send. Neither candidate gave the remote Send instruction to the ten negative cases. The four final misses were the dispatch, narration script, review text and product description prompts. These are bundled phrasing tests. They do not isolate one word as the cause.

2.17.76 also triggered on six publication dates in the initial set. The final development run had zero false positives on the three development sets. This is training-set performance, not a generalization estimate. The fresh ten pairs are small, handwritten and not user votes.

From this directory run python scope.py 326 331 332 333, python holdout.py 326 331 332 333, python unseen.py 326 331 332 333, then python blind.py. The CSVs contain the prompts and outcomes. The final blind script checks the candidate archive hash before scoring.
