# Fine adjustments to the glass

[Try the original and revised apps](http://127.0.0.1:48731/423/Review) or [compare skill revisions](http://127.0.0.1:48731/423/Revision). Drag one panel a short distance toward its axle and retrace the same path. Compare how easy it is to stop at a particular angle. The first study only asked whether a visible panel moved independently and could be undone.

## Results

Each group contains two panels from four apps. The two panels share code within a build. These are 24 paths across 12 builds on one brief.

| Condition | Median travel in 24 px | Median largest step in 2 px | Largest single step |
|---|---:|---:|---:|
| No skill | 14.5° | 2° | 2° |
| 2.18.9 | 47.5° | 6.05° | 28° |
| 2.18.11 | 63.5° | 9.5° | 15° |

All 24 moved only the intended panel and retraced their displayed angles exactly. One prior assisted sample exceeded the exploratory threshold of 20° in 2 px. A revised sample covered 107° over 24 px. The revised outputs often require very small pointer motions for fine control. Each build has different artwork, grip radius, angle range and camera projection. A large turn can be geometrically correct. No user preference or accuracy advantage follows from speed alone.

## Next test

Collect time and endpoint error for small target angles on matched screen geometry. Compare normal dragging with a precision modifier that lowers gain and reanchors on transitions. Keep exact contact for grips far from the projected pivot when well conditioned. Check again with the camera tilted, angle clamped and pointer retracing. Preserve immediate keyboard nudges and one Undo per gesture.

Run trace.py then summary.py with the same Edge and Playwright setup as research-423. Each JSON file retains 27 samples including press and release and hashes for eight images. See protocol.md for the path definition. The progression uses each build's calibrated grip. The measurements describe displayed values.

