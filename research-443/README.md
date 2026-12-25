# Sunyard · Initial camera and panel selection

[Try both views](http://127.0.0.1:48731/443/Review). Before moving the camera, try grabbing each panel with the pointer. Try Phone width as well. The panel labels in the scene are independent of the blind A/B assignment.

The starting view rendered one solar panel almost edge-on. The diagnostic copy changes a single camera setting, reflecting the starting azimuth from 0.64 radians to π − 0.64 radians. Reset view also uses it. Neither panel's tilt, shape, scale nor hit test changed. The original remains in study 442. This comparison isolates a proposed fix and does not measure a skill version.

| Width | First panel area, original → changed | Second panel area, original → changed | Second panel vertical span near center |
|---|---:|---:|---:|
| 1280 | 3,468 → 9,328 | 1,536 → 12,948 | 10 → 110 |
| 680 | 880 → 2,240 | 400 → 3,080 | 6 → 52 |
| 390 | 1,112 → 2,924 | 504 → 4,036 | 6 → 60 |

Area is approximate square CSS pixels. Height is CSS pixels in the longest contiguous run at the median sampled x coordinate. The scene changes size when its layout stacks, so compare views at equal widths. Both originals and edited copies responded to all 12 precise drags without moving the other panel. The second target grew by 7.7 to 8.4 times. The result describes pointer geometry in one app. It does not estimate task completion time, preference, touch accuracy or benefit across other apps. The changed view reverses the apparent left/right order of the two panels and shows the back of the building.

The general design lesson is to check the opening camera using the initial object poses. Show a usable face of each draggable part, preserve the subject's orientation when needed and verify on the smallest supported viewport. If a fixed view must stay edge-on, consider an accessible grip. Avoid invisible oversized targets that interfere with camera orbit or neighboring parts.

Run measure.py with Playwright, Pillow and Edge. The original and reflected directories hold hash-linked screenshots and JSON observations. pick.js uses browser hit testing every two CSS pixels. compare.py creates a fresh gallery and refuses to overwrite one. verify.py checked all 36 replay positions, independent tabs and fullscreen dragging on both sides at 390 and 1280 CSS pixels. The normal hub retains votes locally. The sample prompted the test and is not a held-out trial.
