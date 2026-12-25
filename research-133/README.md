# Bayline · Competing pointers

[Open the blind review](http://127.0.0.1:48731/133/Review). Rate design first. Step through recorded kiln coordinates for two fingers or a mouse plus a touch. The live app supports direct interaction. Submit stores votes on the local machine.

This experiment uses the original study 117 builds. Two runs per model and condition with 2.17.18. These are new interactions on old apps. The measurements do not test the new Inkroom wording.

| Test | Without | With |
|---|---:|---:|
| Mouse with a second touch · Second pointer leaves object still | 4/4 | 4/4 |
| Mouse with a second touch · Continued drag and correct final pose | 4/4 | 4/4 |
| Mouse with a second touch · Final pose plus Undo and Redo | 0/4 | 4/4 |
| Mouse with touch cancelled · Second pointer leaves object still | 4/4 | 4/4 |
| Mouse with touch cancelled · Continued drag and correct final pose | 4/4 | 4/4 |
| Mouse with touch cancelled · Final pose plus Undo and Redo | 0/4 | 4/4 |
| Two fingers released · Second pointer leaves object still | 4/4 | 4/4 |
| Two fingers released · Continued drag and correct final pose | 4/4 | 4/4 |
| Two fingers released · Final pose plus Undo and Redo | 0/4 | 4/4 |
| Both touches cancelled · Second pointer leaves object still | 4/4 | 4/4 |
| Both touches cancelled · Continued drag and correct final pose | 0/4 | 4/4 |

Edge received browser-generated touch and mouse events on the canvas. The first pointer dragged the blue kiln, the second touched the moving object and moved independently, then the first continued. The mixed tests end or cancel only the touch before the mouse releases. The two-touch tests release or cancel both together. Final pose requires the other equipment to stay still. Undo and Redo check the entire set of displayed coordinates. A cancelled two-touch drag is scored by restoration, since there was no prior edit to undo. This tests browser input emulation, not hardware-specific palm rejection.

Checked 448 replay rows across two widths. The live keyboard smoke test moved the kiln in 16 of 16 panels. This check is separate from the recorded pointer evidence. Gallery controls also permit independent interruption experiments. Code uses adjacent studies in the original workspace. No votes included.
