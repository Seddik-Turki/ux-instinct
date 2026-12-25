# Limelight · Stage planner

[Blind review](http://127.0.0.1:48731/177/Review)

Fresh brief with no shortcut, undo, focus or visual styling hints. Freeze before checking activation. Automatic inline hook, same settings and prompt, no extra design skill or quality retries. Two runs per model and arm, balanced order. Test original apps offline in Edge. Compare human design votes separately.

Primary sequence. Select the piano from the list. Hold Right for five keydowns and release. Change view to overhead, select the sofa and tap Right. Undo twice, then redo twice. The first undo should restore the sofa only, the second should restore the piano. Redo should replay both in order. Require distinct movements, no unrelated lamp changes, multiple increments on hold, a working view switch and exact restoration. Repeat without a view switch. Secondary tests cover drag accuracy, cancellation, keyboard focus, title editing, reloading and layout. Record unsupported interactions and harness failures separately.

| Interaction | Without | 2.17.35 |
|---|---:|---:|
| Hold moves piano | 4/4 | 4/4 |
| Select sofa and move it alone | 4/4 | 4/4 |
| Undo twice with changed view | 0/4 | 4/4 |
| Redo twice with changed view | 0/4 | 4/4 |
| Full sequence with changed view | 0/4 | 4/4 |
| Full sequence without view change | 0/4 | 4/4 |
| Piano alone moves under pointer | 4/4 | 4/4 |
| Drag, undo and redo | 0/4 | 4/4 |
| Escape rollback | 2/4 | 4/4 |
| Focus loss rollback | 0/4 | 4/4 |
| Native title selection | 4/4 | 4/4 |
| Title edit and undo | 4/4 | 4/4 |
| Touch cancellation restored | 1/4 | 4/4 |
| Next touch drag commits | 4/4 | 4/4 |
| Touch cycle with undo and redo | 0/4 | 4/4 |
| Secondary finger ignored | 4/4 | 4/4 |
| Owner continues moving | 4/4 | 4/4 |
| Two-finger history cycle | 0/4 | 4/4 |
| Position survives reload | 2/4 | 0/4 |

## How to review

Rate design before opening the task. Solo gives the apps the full panel width. The four step-by-step recordings cover changing views, staying in the same view, interrupted touch and two fingers. They show original measurements, independent of what you do in the live panels. Submit stores the vote on the local hub.

## Reading the results

All eight apps supported arrow movement. Only the four skill builds completed the full move history in both views. Since the same gap also appeared without a camera change, the experiment does not isolate a camera-specific gain. All eight moved the piano alone during the first pointer drag. Only one unassisted app and all skill apps restored its position after a cancelled touch. Every app accepted a new drag after cancellation and kept a second finger from moving the piano on its own.

The skill builds did worse at preserving the moved prop across reload. Persistence was not requested. This is an exploratory measure of interruption recovery. The test waited 800 ms after a single key move, then reloaded in the same browser context. It does not measure long-term durability.

Median reported output rose from 12,926.5 to 15,664.5 tokens, about 21%. Uncached input rose from 4,204.5 to 7,832. The 1,097-character hook was supplied inline. Execution context, cache behavior and failed commands affect totals. This does not measure independent discovery or the cost of the hook alone.

## Checks and limits

Edge ran the standalone apps offline at desktop and emulated phone widths. CDP generated touch input. We verified trusted pointer cancellation and two contacts on the canvas. This does not substitute for testing real touch hardware. Camera change requires a view-control click and changed canvas screenshot. We tested the visible numbers, not hidden state. One adapter initially split the prop name twice. Its .initial records remain. We corrected the reader and repeated those measurements on the original app.

The HTML layout scan found no text-box intersections or page overflow at 390, 600, 900 or 1280 px. On a separate instrumented page we compared black and white canvas lettering. The unassisted mobile build in one pair lost 37 of 192 measured UPSTAGE pixels under the lamp at 390 px. Desktop showed zero missing pixels for that label. This method can miss text drawn one letter at a time, repeated strings, transparent lettering and labels outside the canvas. It is a screening tool. Inspect visual quality separately.

All 16 live movement checks agreed with standalone movement availability. We checked 512 recording rows against the stored positions, and used disposable votes to verify Submit, updates, persistence and retry. Reproduction uses the neighboring research folders. The archive includes the original HTML, recorded data and frozen package. It includes no votes.
