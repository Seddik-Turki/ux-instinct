# Recalculate the grab offset on viewport change

[Try the original and adjusted behavior](http://127.0.0.1:48731/246/Review) · [Results](results.csv) · [Broader sample](../research-245/README.md)

One archived Astra 6.3 museum planner received a local change. The original remains hash-checked in study 218. The original drag used a floor intersection offset computed at pointerdown. Resizing the canvas changed that projection. The next move or release used the old offset and displaced the object. The local copy remembers the previous client point, computes its floor intersection under the new projection and resets the offset to the last object pose before applying any further motion. The original snapshot, pointer ownership and commit logic remain in place.

| Width after drag began at 1280 | Original displacement | Adjusted displacement |
|---|---:|---:|
| 1040, move two pixels | 3.191 m | 0.058 m |
| 1040, release without moving | 3.150 m | 0 m |
| 960, move two pixels | 4.507 m | 0.064 m |
| 1450, move two pixels | 1.523 m | 0.050 m |
| 1280, move two pixels | 0.050 m | 0.050 m |

Escape restored the original pose in both variants. Only the adjusted variant also avoided the jump before Escape. Undo and Redo replayed the committed pose on both sides. This design prioritizes continuity in world space. The object can appear away from the pointer after the view changes. A product that requires a strict screen-space grab may instead cancel and restore the preview. The code addresses object dragging in this planner, not orbit gestures or general camera motion.

Run patch.py then exercise_drag.py and compare.py. verify.py checked 160 replay rows and four live panels. ballot_test.py used a separate server for the one-pair submission test. The initial runner lacked the adapted metadata sidecar and was corrected before testing the variant. This is a local demonstration and does not measure new generations.
