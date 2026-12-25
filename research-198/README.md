# Joinery · Key release outside the app

[Interactive A/B and recordings](http://127.0.0.1:48731/198/Review)

Eight original apps from 191. Two Astra 6.3 pairs and two Sol 6.2 pairs. No new generations. One clean Edge context per app and condition. The new recordings plot movement relative to the starting point. Compare the exact coordinate pairs in the table.

| Condition | Measure | Without | 2.17.39 |
|---|---|---:|---:|
| Release outside | Move, return and tap | 4/4 | 4/4 |
| Release outside | First Undo restores held position | 2/4 | 4/4 |
| Release outside | Second Undo reaches start | 0/4 | 4/4 |
| Release outside | Both undos and redos | 0/4 | 4/4 |
| Release outside | Position on reload | 3/4 | 4/4 |
| Release outside | Complete path | 0/4 | 4/4 |
| Switch objects | Move, return and tap | 4/4 | 4/4 |
| Switch objects | First Undo restores held position | 2/4 | 4/4 |
| Switch objects | Second Undo reaches start | 0/4 | 4/4 |
| Switch objects | Both undos and redos | 0/4 | 4/4 |
| Switch objects | Position on reload | 3/4 | 4/4 |
| Switch objects | Complete path | 0/4 | 4/4 |
| Release inside | Move, return and tap | 4/4 | 4/4 |
| Release inside | First Undo restores held position | 2/4 | 4/4 |
| Release inside | Second Undo reaches start | 0/4 | 4/4 |
| Release inside | Both undos and redos | 0/4 | 4/4 |
| Release inside | Position on reload | 3/4 | 4/4 |
| Release inside | Complete path | 0/4 | 4/4 |

## Interpretation

Each hold contains five trusted arrow keydowns, four marked as repeats. The lost-release condition moves focus to another document before releasing. Each original viewer received a trusted blur and no ArrowRight keyup. The comparison releases inside the same app, with or without selecting another item. Each test then taps Right once, undoes and redoes twice and reloads. The focus transfer simulates a missing key release. It does not reproduce every form of OS app switching.

A failure that also occurs in the release-inside case does not isolate a blur defect. These are repeated measurements of existing builds. Do not count repeated design votes as independent samples. The live panels were checked for movement agreement with standalone apps. The replay checker verified 1,072 step rows across two widths.
