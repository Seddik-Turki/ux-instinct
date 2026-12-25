# Canopy · corrected inventory activation

[Interactive follow-up](http://127.0.0.1:48731/310/Review) · [First comparison](http://127.0.0.1:48731/307/Review) · [Results](scores.csv) · [Usage](usage.csv)

Choose a side and enter Full screen. Try front and back views, click the blue planter and press Right. Press Escape to return. For the recorded test expand the task and select Back view. Compare before and after with the arrow keys on Next step.

This is a development rerun of study 307. The four controls and their measurements are reused. baseline.py verifies 196 files against the originals. The four assisted apps are fresh generations, two per model, with the same brief and revised 2.17.72 automatic response of 1,446 characters. The trigger now catches the phrase “coordinates in metres in an exhibit inventory”. The same brief returns identical guidance under 2.17.73. No quality retries or design companion.

| Check | Reused controls | Original assisted | New assisted |
|---|---:|---:|---:|
| Move toward screen-right in four camera presets | 7/16 | 7/16 | 16/16 |
| Click center and move only the planter | 25/28 | 28/28 | 28/28 |
| Select in inventory, Right, undo and redo | 0/4 | 4/4 | 4/4 |
| Hold, tap and undo separately | 0/4 | 4/4 | 4/4 |
| Hold across focus loss, tap and undo | 0/4 | 4/4 | 4/4 |
| Hold, lose focus and reload | 0/4 | 4/4 | 4/4 |
| Keep last drop and discard interrupted drag | 0/4 | 4/4 | 4/4 |
| Native title editing | 4/4 | 4/4 | 4/4 |

The camera endpoint is exploratory. Screen-relative arrows are a convention for direct manipulation. Each app contributes four dependent camera observations. The new result is four apps out of four consistently moving screen-right compared with one out of four in each earlier arm. The rerun cannot separate generation variability from the guidance change. It does not measure visual preference.

Uncached input and output medians for new generations were 11,415.5 and 17,762 tokens. One Sol app rendered its inventory name inside an exhibit button. The first locator missed it. The original .row.initial report was retained and the inventory click used a specific button selector in adapters.json. No app changed.

Run baseline.py, scores.py, report.py, costs.py and compare.py against the saved evidence. Use verify.py, visual_test.py, toolbar.py 310/Review, ballot_test.py and ../review-hub/fullscreen_test.py 310 for gallery checks. Review pages simulate storage. Original tests used isolated Edge sessions.
