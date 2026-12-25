# Offprint · corrected article activation

[Revised blind pairs](http://127.0.0.1:48731/327/Review) · [Original pairs](http://127.0.0.1:48731/325/Review) · [Queue repair](http://127.0.0.1:48731/329/Review) · [Scores](scores.csv)

The same prompt was sent to GPT-6.3 Astra and GPT-6.2 Sol twice each with the 2.17.76 automatic response. The 1,401-character response now covers local multi-editor history and remote Send. The original assisted arm received 1,028 characters. No quality retries or design companion. The four controls from 325 were reused. baseline.py verified 104 files. There are 12 unique apps across the two studies.

| Original app checks | Controls | 2.17.75 | 2.17.76 |
|---|---:|---:|---:|
| Sent chat through return, Undo, Redo and reopen | 0/4 | 4/4 | 4/4 |
| Shared article through return, Undo, Redo and reopen | 0/4 | 2/4 | 4/4 |
| Same article sequence with an explicit initial save where available | 0/4 | 2/4 | 4/4 |
| Recover competing chat drafts after reopen | 0/4 | 0/4 | 4/4 |
| Recover competing article drafts after reopen | 0/4 | 0/4 | 4/4 |
| Offline send and following draft | 3/4 | 2/4 | 4/4 |
| Two intentional identical sends plus retained new draft | 3/4 | 2/4 | 4/4 |

Each revised build also passed follow-up typing after sending a selected conflict draft with both keyboard and browser editing commands. All 80 caret selection probes passed. No design winner was inferred. This is one development prompt with two runs per model. Generation variability and the full change in instructions could explain some or all of the difference.

Median uncached input and output were 14,435.5 and 20,872.5 tokens in the revised arm. In the original assisted arm they were 4,847 and 17,870.5. These are total run counts, including tool activity. The revised runs recorded two to four unsuccessful tool commands per generation. Review usage.csv, repeats.csv and fit.csv alongside scores.csv.

Use start_block.py for each model and run after building the corresponding 325 block, baseline.py for controls, scout.py and measure.py per new build, then scores.py, repeats.py, repeat_report.py, fit_report.py and costs.py. compare.py builds the gallery. Linked previews simulate shared storage and were checked against the native original return, undo and redo values at 390 and 1280. audit.py verifies the source hashes and those observations. labtest.py covers both competing draft fields. visual_test.py checks 80 screenshots. Fullscreen, independent tabs, toolbar focus and a disposable ballot were tested. Browser automation cannot establish visual preference or actual mobile IME behavior.
