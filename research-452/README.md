# Readable angle labels

[Open the interactive comparison](http://127.0.0.1:48731/452/Review). Choose Replay tests at 390 px. Follow the left label through orbit and zoom. Try dragging a label in fullscreen.

This isolates label placement on an unchanged Sunyard scene. One copy uses its original placement. The other measures the project heading, viewer tools, instructions and first label, picks the nearest open position for each badge and points a line back to the anchor. No new controls. The chat and history defects from study 447 remain in both copies. This is a controlled viewer experiment, excluded from model scores.

measure.py captured each copy in Edge at 11 widths from 320 to 1440 CSS pixels, at initial load, after orbiting and after zooming. audit.py found at least one label rectangle touching reserved content in 13 of 33 original views and none in the changed copy. Nine original views also had intersecting text. Both labels remained visible in all 33 views of both copies. The angles matched. Encoded canvas hashes differed for 19 captures. A separate geometry.py check compared sequences of 2D canvas path coordinates and transforms during forced redraws for the same viewport sequence. All 33 matched. This does not establish pixel identity or test every possible camera pose.

build.py adapts the local gallery scripts. comparison.py builds once. verify.py compared every embedded replay with its capture at 390 and 1280, checked both fullscreen viewers, moved each angle label and confirmed the edit survived exit. New tab opens an independent copy. Timing during rapid orbit, obstruction by leader lines and dense layouts with more than two badges remain unmeasured.
