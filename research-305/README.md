# Landscape layout experiment

[Try two blind comparisons](http://127.0.0.1:48731/305/Review) · [Diagnostic study](../research-304/README.md)

Each comparison pairs the same Astra control app with a manual CSS adjustment. These are targeted repairs of known misses, separate from skill performance. At 560–760 px wide and at most 430 px high the existing inventory moves to a scrollable side column. The camera controls take less space. repair.py records both hashes and compare.py checks the app beyond the stylesheet is unchanged.

The blue pedestal passed the center click and Right arrow check in six of six patched windows at 568 × 320, 667 × 375 and 720 × 360. Two original windows already passed. The scaled gallery passed the same six checks in each of two host widths, 390 and 1280. An initial phone test clicked the inactive panel because the review opens one side on small screens. verify.py now activates Both first. The review simulates window dimensions and uses a mouse and keyboard. Touch gestures and all possible camera angles remain untested.

Run repair.py, compare.py and verify.py --prep on a fresh copy. Run verify.py against the served page. ballot_test.py uses a disposable inbox.

The 12 DOM checks in labels.py found one page overflow in the originals at 568 px and none in the repairs. No intersecting text ranges or overflowing button contents were flagged. This check excludes text drawn inside canvas and SVG.
