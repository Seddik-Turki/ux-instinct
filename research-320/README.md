# Canopy · keyboard paths after a free orbit

[Motion replay and live comparison](http://127.0.0.1:48731/320/Review) · [Recorded deltas](orbit.csv)

Use Motion replay. Compare the ring at the starting point with the dot after five Right presses and then five Up presses. Switch the orbit direction or turn off 3× detail. The live frames are the same apps as 310. Measurements use separate browser contexts with the original apps.

| Versions | Right | Up | Both |
|---|---:|---:|---:|
| No skill | 5/8 | 2/8 | 2/8 |
| 2.17.71 partial activation | 5/8 | 1/8 | 1/8 |
| 2.17.72 corrected activation | 8/8 | 8/8 | 8/8 |

The results cover two gestures per build, four builds per group and one synthetic brief. Each gesture moves horizontally 158 px and down 32 px, starting on a clear area of canvas. We check that object coordinates are unchanged and the projected blue patch moves by at least five pixels. Each keyboard sequence must change only Iris. Its projection must travel more than two pixels along the requested screen axis and farther along that axis than across it. Confidence requires a sufficiently large blue component before and after, with limited area change and no selection movement.

This tests a screen-relative convention. Some specialist tools intentionally use fixed world axes. Results do not cover arbitrary camera elevations or real touch input. The trials extend the existing builds and do not add independent generated examples.

Use orbit.py 307 and orbit.py 310, then compare.py. verify.py checks all 96 rendered captures against original JPEG data and marker coordinates at two widths. Standalone, fullscreen and disposable submission checks passed.
