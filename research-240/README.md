# Arrow movement across resizes

[Open eight pairs](http://127.0.0.1:48731/240/Review) · [Per-build results](results.csv)

Select the blue item in the inventory and tap Right. Narrow to 390 × 800, undo, widen to 740 × 390, redo, then repeat Undo and Redo at 1280 × 800. No refocusing between steps. Compare all three objects using the inventory. The images at steps 3 to 5 come from the same trial.

| Full desktop Edge sequence | Without | With |
|---|---:|---:|
| Arrow moved only the blue object | 4/8 | 8/8 |
| Resize itself left coordinates unchanged | 8/8 | 8/8 |
| Move followed by accurate narrow Undo | 1/8 | 8/8 |
| All steps including both Redos | 1/8 | 8/8 |

These are archived Orbit Hall and Kiln apps from studies 218 and 227. Each was sampled once with desktop keyboard events, including at phone dimensions. This compares complete workflows. Failure can precede the resize. The data do not establish that resizing caused a failure.

No DOM text intersections or horizontal page overflow flagged across the sampled states. Canvas labels were detectable in six controls and all eight assisted builds. A projected logo on a wall triggered one control warning. Its rotated text bounds can overlap without a visible collision. In that same app at 740 × 390 the instruction strip covers part of the scene. Review visually, especially for overlays on geometry. No aesthetic ballots are inferred.

Run resize.py 218 and resize.py 227, report.py, prepare.py and compare.py. verify.py checked 288 table rows and 96 screen capture placements at two widths. ballot_test.py checked Submit, recovery, editing and retry against a disposable server.
