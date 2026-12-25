# Bayline · Focus interruption

[Blind review](http://127.0.0.1:48731/146/Review). Open the task, select Interrupt drag, move the blue kiln and keep holding as focus returns. Drag a bit more and release. Re-arm the test for each attempt. The keyboard recording follows a separate trial.

| After focus changes | Without | With 2.17.18 |
|---|---:|---:|
| Drag cancelled and stayed cancelled | 0/4 | 4/4 |
| No additional movement on key repeat | 0/4 | 4/4 |

Two Astra 6.3 and two Sol 6.2 runs per arm from study 117. New interactions on old files, not a test of the latest release. The mouse case expects an unfinished drag to be cancelled. The keyboard case keeps the first three Right steps and checks for unintended additional steps after returning, clicking the same kiln and receiving two repeat keydowns before keyup. These are explicit interaction policies.

All 16 trials registered trusted window blur and focus events using a temporary frame inside a visible document. This is a focus change, not OS backgrounding. A separate headless tab switch produced no blur and was excluded. An early event log shadowed a function named trace in one app. Both affected trials were rerun with a distinct variable. Invalid logs are retained.

Checked all 192 replay rows across two widths. The live desktop Interrupt drag control produced the expected browser focus event and the recorded outcome in 8/8 panels. A separate keyboard smoke check moved the kiln in 15/16 panels. Browser timing and input focus can affect that live check. Ballot tests used disposable votes. Scripts rely on adjacent studies.
