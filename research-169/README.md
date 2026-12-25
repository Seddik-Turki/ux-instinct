# Bayline · Returning after a held arrow

[Blind comparison](http://127.0.0.1:48731/169/Review) · [Earlier vs later](http://127.0.0.1:48731/169/Revision)

Select the kiln. Hold Right for five keydowns, release, tap Right, undo twice and redo twice. On the second path, change focus before releasing, then select the kiln again before tapping. Undo should remove the tap first. One more Undo should return to the original location. A cancelled hold is acceptable if it does not add a phantom history step.

| Outcome | Without | 2.17.16 | 2.17.18 |
|---|---:|---:|---:|
| Separate tap after normal release | 0/4 | 4/4 | 4/4 |
| Full normal cycle | 0/4 | 0/4 | 4/4 |
| Separate tap after interrupted release | 0/4 | 4/4 | 4/4 |
| Full interrupted cycle | 0/4 | 0/4 | 4/4 |

These are 12 frozen apps from study 117 for one synthetic 3D task on Astra 6.3 and Sol 6.2. The results support retaining the held-key check. They do not establish a separate benefit for focus loss. Both paths showed the same outcomes.

The original-file test used Edge and a temporary frame for a trusted focus change. The initial blur probes attempted to refocus a canvas and missed key input. They remain in the blur JSON files and are excluded. The replacement return probes verified a trusted blur, no observed keyup in the original app and a fresh non-repeating keydown after reselection. The galleries display recorded coordinates from the scored paths. For the live panels we tested movement and undo at 390 and 1280 px. No generated app was edited.

Run keys.py and restore.py with the original study folders available. Use build.py and compare.py to rebuild the two pages. The scripts require the neighboring review hub for gallery tests.
