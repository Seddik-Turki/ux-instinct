# Pinwheel · Field history and interruption recovery

[Four blind pairs](http://127.0.0.1:48731/350/Review) · [Earlier round](http://127.0.0.1:48731/347/Review) · [Toolbar diagnostic](http://127.0.0.1:48731/351/Review) · [Send diagnostic](http://127.0.0.1:48731/353/Review) · [Results](audit.csv)

Full screen keeps the session. New tab opens a fresh independent workspace. Link tab gives a second view of that side's practice data. In Replay tests, use left and right to compare versions and up and down to move through a sequence. Submit votes stores your preferences locally. The trials measure behavior. Please judge appearance separately.

## Study

Four new generations used the automatically triggered 2.17.87 inline hook. Two runs per model on GPT-6.2 Sol and GPT-6.3 Astra. The frozen runner appended the hook result to an unchanged synthetic brief in a clean environment. No design companion, manual activation or quality retries. Identical controls were verified against 341, with existing measurements from 347. This is an iterative development comparison on one brief. Each column contains four builds. Reused controls and percentages from repeated prompts are poor estimates of general performance.

| Outcome | Alone | 2.17.86 | 2.17.87 |
|---|---:|---:|---:|
| Starts and follows a full turn plus 24° | 3 | 4 | 4 |
| Held arrow movement undoes and redoes as one edit | 0 | 4 | 4 |
| Escape, late release and reload restore the scene | 0 | 4 | 4 |
| Tab interrupts another drag and preserves Redo | 0 | 4 | 4 |
| Small post-resize step | 0 | 4 | 4 |
| Independent brief Undo and Redo with chat unchanged | 0 | 1 | 4 |
| Brief recovered on reopening | 3 | 3 | 4 |
| Draft recovered on reopening | 0 | 4 | 4 |
| Exact final insert on immediate close, brief and chat | 0 | 3 | 4 |
| No duplicated IDs in sampled documents | 4 | 3 | 4 |
| Button sends once | 4 | 3 | 3 |
| Enter sends once | 4 | 4 | 4 |
| Second tab gets draft and sends, first clears and remains clear through Undo and reopening | 0 | 4 | 3 |

The two new Sol builds used WebGL. Both started. The other two used different rendering paths. One original control with a shader failure remains in the denominator. Both groups responded to arrow keys in all working viewers. In the new group all four returned to the starting angle after orbiting and dragging out and back. Post-resize movement ranged from 0° to 2° for a two-pixel mouse step. Control changes were 6°, 25° and 32°. Mean generated output was 18,143 tokens with the cue and 13,181 alone. No outer layout warnings at five widths. These checks cannot establish visual quality inside fields or subjective design preference.

## What failed

One sandboxed chat frame allowed scripts and blocked form submission. Its enabled Send button silently did nothing. Enter worked. The button failure remains in the primary send and two-tab tests. The post-send history check ran separately through Enter on that build. After a successful delivery all four builds kept sent text out of Undo, restored a later draft and independently undid the brief edit via both keyboard and document commands. The original failed button traces are retained. The controls never shared the draft with the second tab, so the remote test stopped short of sending. Historical remote trials used the available sending route, including Enter on a previously disabled button. These compound results combine different failure points.

The first standalone-tab pass exposed an early render before the camera existed in one app. It recovered once the viewport had dimensions. The hub now waits for a measurable viewport before loading a standalone sandbox. No original benchmark HTML or native score changed. The before state is in hub-before.js and tabProbe.json.

## Verification

Run audit.py --live with offline Playwright, Pillow and Edge. It verifies the frozen inputs and source digests, original control hashes, traces, 656 replay comparisons across two widths, all eight independent tabs and both fullscreen sides at two widths. The live tests use isolated ballots. One gallery adapter relays editor commands across opaque frame boundaries. It can affect composition and timing. Native scores use the original standalone documents.

interrupt.py commits a turn, undoes it, starts another turn, presses Tab while holding the pointer, moves, releases, refocuses the original target and redoes. remote.py opens a second tab and checks a shared draft. abrupt.py inserts text mid-field and closes the tab without a deliberate wait before reopening. That is a tab-close test, not an OS crash. previous.py ran the added probes retrospectively on 347. parse_labels.py reads the last three angles from a saved trace where a fourth transient readout appeared. Original traces are retained. A control's original instrumentation collided with a function named trace. The probe was rerun with a distinct event log. No model output was regenerated.

visibility.py checked three fresh independent launches after the hub fix. Each started without errors and rotated the blue leaf from 194° to 226°. A diagnostic zero-width frame reproduced the camera error. A separate guarded draw prevented it. Both recovered once visible. See visibility.json. The test used an isolated synthetic origin after an earlier empty-page fixture caused an Edge renderer failure.
