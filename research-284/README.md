# Daybreak · photo studio

[Interactive A/B](http://127.0.0.1:48731/284/Review) · [Frozen brief](brief.txt) · [Protocol](protocol.md) · [Per-build scores](results.csv) · [Tokens](usage.csv)

Two runs per condition on GPT-6.3 Astra and GPT-6.2 Sol. Each model processed the four requests in alternating order across two blocks. The two model streams ran concurrently. The archived 2.17.66 hook chose a 1,448-character inline cue automatically. The runner appended that cue for the assisted builds. No companion design skill, keyboard instructions or persistence requirements were in the synthetic user brief. This tests routing and resulting apps. It does not measure automatic skill discovery in a new installation. No app was regenerated for quality.

Start with design. Under the task, choose Back view, compare the pedestal before and after four taps on Right and check how the object's X coordinate changes. Choose Lose focus and reload to see whether the edit survived. Align objects and narrow the screen tests label visibility. In the live apps, try editing the title and undoing that edit separately from moving the equipment. Use the review toolbar's A or B button with Left or Right to move between sides. Home shows both. Submit saves votes on this PC.

| Builds passing | No skill | 2.17.66 |
|---|---:|---:|
| Move only the pedestal with Right | 4/4 | 4/4 |
| Reload after losing keyup | 0/4 | 4/4 |
| Undo and redo a held key and separate tap after interruption | 0/4 | 4/4 |
| Restore the last released drag when the next drag is interrupted | 0/4 | 4/4 |
| Native title selection, replacement, undo and redo | 4/4 | 4/4 |
| Keep keyboard edit and abandon a drag when focus leaves | 0/4 | 4/4 |

The final row is supplementary. The pointer release happens after focus returns to a different frame. The keyboard recovery test moves focus to another frame and releases the key there. It is a real focus boundary within the browser. A hardware or OS interruption can differ. All originals ran in separate local Edge contexts with network disabled. Live previews simulate storage.

[Camera views](../research-287/README.md) show why movement alone is insufficient. All eight apps moved with arrows. Two controls moved the opposite way in Back view. [Label measurements](../research-288/README.md) show three names on all four assisted canvases after alignment and at 390 px, versus one control. No overlapping text boxes were detected. One control overflowed at 320, 390 and 600 px, with a visibly cut-off title and camera controls. Two assisted apps raised crop warnings for deliberately hidden accessibility text. Human design preference is still open.

Median uncached input was 7,669.5 tokens without the skill and 11,831.5 with it. Median output was 12,691 and 17,030 respectively. The assisted runs had a median 2.5 failed tool commands, so generated app quality was verified independently. These are whole-run costs. One new app with two repetitions on each model cannot isolate the effect of the latest wording change.

To reproduce local measurements use scout.py, legibility.py, bench.py and handoff.py with Python, Edge, Pillow and Playwright. Run camera.py and report.py in 287, then nearby.py and report.py in 288. In this folder run costs.py and compare.py. Use verify.py, visual_test.py, live.py, toolbar.py 284/Review and ballot_test.py. The ballot QA uses a disposable inbox. prepare.py was a one-time scaffold and is not a reproduction step.
