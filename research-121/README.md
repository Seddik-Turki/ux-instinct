# Folklore · Separate editing histories

[No skill vs revised](http://127.0.0.1:48731/121/Review) · [Earlier vs revised](http://127.0.0.1:48731/121/Revision)

Folklore follow-up, same prompt as study 119. Compare four fresh automatically routed 2.17.20 builds with all four prior 2.17.19 and four prior baseline builds, paired by model and run. No quality retries or extra design skill. Two runs per model, Astra 6.3 and Sol 6.2, medium. First outcome: native browser command sequence Undo notes, Undo chat, Redo notes, Redo chat after editing notes and then chat. Preserve focus and both field values after each command. Check Ctrl+Z and Shift redo separately. Retain cross-tab, offline and composition tests. Keep preview compatibility separate from original standalone scoring. No change to the opaque sandbox. Development prompt, historical comparators.


| Test | No skill | Prior | Revised |
|---|---:|---:|---:|
| Keyboard undo notes first | 0/4 | 4/4 | 4/4 |
| Keyboard undo and redo both | 0/4 | 4/4 | 4/4 |
| Browser command undo and redo both | 0/4 | 1/4 | 4/4 |
| Switch away and back | 4/4 | 4/4 | 4/4 |
| Reopen notes and draft | 4/4 | 4/4 | 4/4 |
| Both changes across tabs | 0/4 | 4/4 | 4/4 |
| One copy after reconnect | 4/4 | 4/4 | 4/4 |
| Sent once and composer empty on reopen | 4/4 | 4/4 | 4/4 |
| Latest unsent draft survives reconnect | 4/4 | 4/4 | 4/4 |
| Exclude provisional composition | 0/4 | 4/4 | 4/4 |
| Confirm and undo composition | 4/4 | 4/4 | 4/4 |
| Tab forward and back | 4/4 | 4/4 | 4/4 |

Revised means 2.17.20, prior means 2.17.19. Each column includes two generations from Astra 6.3 and two from Sol 6.2. The new builds received locally routed text inline. Original builds and their previous measurements are unchanged. Tab traversal is an additional fresh test for all 12 builds. Results measure the same task repeatedly and do not establish generalization.

The gallery replay displays the start of each notes field and the entire synthetic chat draft at five checkpoints. It uses the standalone runs. Live frames are separate copies and do not mutate the recorded data. For native browser commands the harness dispatches Edge editing commands through CDP. Keyboard input uses Ctrl+Z and Ctrl+Shift+Z. Both check focus and text in both fields after each step. The interruption, composition and offline cases use the same probes as study 119.

The gallery runs the apps in separate sandboxed frames. The earlier build requiring a nested frame adapter retains that adapter in the live gallery only. The standalone scores always use original outputs. Submissions require the local review hub. Scripts use sibling research folders in the original workspace. No real votes included.

## Checks and limitations

The replay compares the two recorded field values after every step and does not display the full body of long notes. The results table also requires the intended focus. The automated replay checks compared 320 displayed rows with the recorded text across two methods, two galleries, four trials, two sides, five steps and two viewport widths.

One fresh app uses two literal empty iframe controls with sandbox="allow-scripts", populated with srcdoc. The original inspector rejected any literal iframe. The study-specific inspector recognizes those two exact tags in that verified file and applies the usual checks to the remaining markup. The HTML under test is unchanged. Browser contexts have network access disabled. Other studies were not modified.

All four new apps fit the page at both initial widths. The 390-pixel screenshots showed no obvious text collision. This does not establish a visual preference or cover all zoom, screen reader, mobile keyboard or browser combinations. Hosted runs included unsuccessful local tool calls and were retained. Automatic inline activation was performed before generation. The skill was not installed into live settings.
