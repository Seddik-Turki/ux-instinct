# Loom · linked document and chat benchmark

[Four blind pairs](http://127.0.0.1:48731/319/Review) · [Manual phone layout comparison](http://127.0.0.1:48731/321/Review) · [Manual send comparison](http://127.0.0.1:48731/322/Review)

Choose Full screen A or B to preserve live state. Escape returns to the pair. The adjacent arrow opens an independent fresh copy. Link tab makes a practice tab sharing one preview's data. Wait for the draft to save before linking. Compare sizes shows five captured layouts per app. Try conflicting drafts uses synthetic divergent edits. Submit votes saves locally.

## Method

Frozen 2.17.74, GPT-6.3 Astra and GPT-6.2 Sol, two generations per model per arm, one synthetic brief and no design companion. The same brief requests editable descriptions, chat and an offline switch. It gives no undo or cross-tab instructions. study.py invokes the packaged route locally and appends its exact automatic response for hosted generation. This exercises routing separately from the client hook installation. Four of four received 1,444 characters. No quality retries. See protocol.md, freeze.json, brief.txt and scores.csv.

## Original builds in Edge

| Successful builds | Without | With |
|---|---:|---:|
| Chat sent elsewhere stays cleared through return, Undo, Redo and reopen | 0/4 | 3/4 |
| Description current through the same sequence, unsaved first edit | 0/4 | 4/4 |
| Description current after explicit save where offered | 0/4 | 4/4 |
| Recover conflicting drafts, chat | 0/4 | 4/4 |
| Recover conflicting drafts, description | 0/4 | 4/4 |
| Offline workflow | 3/4 | 4/4 |

Three controls shared chat initially. No control shared the first unsaved description. All four controls shared after Save, then failed the full sequence. All four assisted chat recoveries also passed follow-up typing with keyboard shortcuts and browser commands. The original test missed a version picker outside the editor frame. initial-selection retains the earlier report. The corrected selector uses the visible native menu in the parent page for both fields. No app, seed or generation changed. One assisted app restored a sent message twice as draft text on Redo. Round 322 isolates a repair. None of the repairs earned benchmark credit.

All 80 caret selection probes passed. The 40 assisted measurements inspect nested editor documents and the controls use main documents, so raw layout flag counts are not directly comparable. Overlap heuristics can include text behind a drawer. Round 321 isolates a verified page-width issue. No human preference is inferred.

Median output tokens were 15,426.5 without and 20,623 with the skill. Median uncached input was 741 and 13,661.5 respectively. Assisted runs recorded 2–3 failed command attempts each in the read-only generator. These are total run costs including tool activity. See usage.csv. This sample cannot establish a general effect on design or cost.

## Reproduction

Use Python with Playwright, Pillow and Edge. Native measures use measure.py per build, then scores.py, costs.py and fit_report.py. compare.py builds Review.html. The gallery simulates shared storage in sandboxed frames. bridge.py adapts direct parent/editor API calls in one build to source-checked asynchronous messages for previews only. The native originals remain unchanged. Browser timing, IME and mobile hardware may differ. verify.py and note.py compare shared values and undo sequences at 390 and 1280. labtest.py checks conflicting drafts. audit.py verifies source hashes and native agreement. ballot_test.py uses a disposable inbox.
