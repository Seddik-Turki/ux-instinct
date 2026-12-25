# Undo across a document and a 3D control

[Try four blind pairs](http://127.0.0.1:48731/498/Review). Open either app in Full screen to keep your work or New tab for a separate copy. Choose Replay tests and step through Synopsis first and Slider first. Submit saves your choices locally.

## What happened

All four automatically assisted builds handled both edit orders. All four plain builds failed at least one step in both orders. All eight accepted the original edit and arrow movement. Two plain builds changed the synopsis while the slider had focus. The other two kept the angle unchanged on Undo. Two plain builds still ended with the expected values after reopening. A final screenshot alone would have missed the wrong action.

This is a new test of eight existing Leafpress builds from [study 488](../research-488/README.md). The assisted apps used 2.18.28 with the automatic prompt only. Two builds per model per condition cannot establish reliability on other products. These are desktop Edge results for one specific focus-based Undo convention. Angle values come from the controls. The test does not measure rendered 3D geometry or visual preference.

## Reproduce

Run cross.py and then panels.py show1-sol-control show2-sol-control. The two plain apps with separate panels require the Jacket tab before the slider can receive focus. Their initial hidden-control traces remain in cross for diagnosis. Scoring reads only the corrected traces in panels for those apps. The correction changes navigation only. No app source was changed.

Run scoring.py for cross.csv. Each command checks the entire synopsis and both angles. A spill means that the command changed the unfocused target. Full success requires verified focus, visible target, no errors, correct intermediate values and both edits present on reopening. comparison.py builds a new Review.html only if absent. Use steps.py, ballot_test.py and verify.py for the review site. The ballot test uses temporary storage.

