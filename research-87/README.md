# Rackhouse · Study 87

Open Review.html first in Edge or Chrome. Give each design a vote before expanding the task. Try Solo, then rate the interactions. Export the ballot before moving the file. Results.html reveals the conditions, with desktop and phone screenshots, trial readings and test outcomes.

## Findings

Both gpt-6.2-astra and gpt-6.1-sol generated two pairs each. Each pair had one plain run and one with automatic hook-inline output from 2.17.0 preview. The generating adapter applied the result locally. No live hook installation. Order reversed on repeat. All eight responses produced usable apps. No retries or manual app edits. This is one synthetic brief, with no design skill or human preference data.

| Test | Plain | Inline |
|---|---:|---:|
| Drag, respect limits and preserve heights through camera changes | 4/4 | 4/4 |
| Working Undo and Redo buttons | 0/4 | 4/4 |
| Ctrl+Z and Ctrl+Shift+Z | 0/4 | 2/4 |
| Escape rolls back | 0/4 | 4/4 |
| Redo still works after Escape | No eligible runs | 4/4 |
| Second finger safe | 2/4 | 4/4 |
| Restore heights after touch cancellation | 0/4 | 4/4 |
| No runtime errors | 4/4 | 3/4 |

Input totals were 73,145 plain and 74,748 guided including CLI context. The 420-character hint was identical across guided runs. Context varied so the difference is not a direct token price for the hint.

Checks used visible height readouts in offline desktop Edge at 1280 × 860. Coordinates were selected from initial screenshots. A second touch moved on the upper shelf while the middle shelf was held. A separate mouse pointer then dragged and released before touch cancellation. This tests mixed input, not a physical touchscreen. The camera test checks a pixel change and unchanged heights, not exact projection. Phone screenshots use 390 px width. The gallery was checked at both widths for voting, reveal, reopening, persistence and CSV export.

## Visual and runtime review

In Astra run 2 inline, the right post and shelf obscure height digits. In Sol run 1 inline, the left post crosses introductory text on mobile. The Sol plain versions also place the drag hint close to or over the feet of the rack. No page overflow was detected on phones. That test misses internal collisions. Sol run 2 inline throws a negative gradient radius error on initial layout, then draws successfully after sizing. The error is recorded in the results and was reproduced in the gallery. Treat these observations as unblinded inspection.

## Follow-up

proposed.txt is an experimental follow-up. It explicitly names pointer ownership, undo shortcuts and label clearance. The local candidate changes 31 of 203 earlier inline responses, all 3D, with unchanged selection and default output. No app was generated with that revision yet. The frozen preview is unchanged.
