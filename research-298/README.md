# Daybreak in short windows

[Interactive comparison](http://127.0.0.1:48731/298/Review) · [Results](short.csv) · [Original study](../research-284/README.md)

Choose Short windows and compare A and B using Left and Right. Start at 568 × 320. Check whether the camera controls leave enough room to see and pick the equipment. Return to the live apps to try movement. The original scenes were centered by scrolling before capture. These are new measurements of the eight outputs from 284 with a new blind assignment. Do not pool them as additional independent builds.

Each app ran in a separate Edge context at 568 × 320, 844 × 390, 1024 × 480 and 390 × 640. The probe identified visible blue pixels, clicked near their median and pressed Right. The coordinates of the blue object alone had to change. This worked on 16 of 16 assisted views and 15 of 16 control views. The remaining control view had no detectable blue target. Review the images before interpreting a pass as usable.

At 568 × 320 one control canvas was only 84 pixels high. The camera strip covered most of the scene. The test still clicked the tip of the blue cylinder. In a second control the scene was cut off and both sides of the interface overflowed. None of the sampled text bounds intersected each other. Canvas text alone included all three equipment names in 16 assisted views and four control views. This measure misses HTML labels and deliberate selection-only displays. Four assisted text crop warnings involved accessibility labels and instructions.

Use short.py, report.py, compare.py, visual_test.py and ballot_test.py. The visual check compared all 32 original captures at each of two review widths and verified live title edits survived opening and closing the viewer. A QA script first pointed at the unfinished Folio gallery. After correcting the URL, the isolated inbox passed partial submission, update, persistence, failure, retry and new ballot checks. No real votes were submitted.
