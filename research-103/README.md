# Soundcheck · Release order

[Plain vs revised](http://127.0.0.1:48731/103/Review) · [Previous vs revised](http://127.0.0.1:48731/103/Revision)

Rate appearance first. Expand the task and step through the six recorded positions. Change the release order. The diagrams plot measured X and Z positions in each app's coordinate system. The live demos remain available underneath. Use Submit votes on the local site. Standalone copies save browser ballots separately.

One finger moved the drums, the second touched the keyboard and moved, then one lifted and the remaining finger moved. If the second finger lifts first, the drums should keep following the first finger. If the first finger lifts first, the other finger should move nothing. Undo and redo were tested after both released.

| Test | Plain | Previous | Revised |
|---|---|---|---|
| Second lifts first | 2/4 | 2/4 | 4/4 |
| First lifts first | 3/4 | 3/4 | 4/4 |
| Undo and redo after release, both orders | 0/8 | 0/8 | 8/8 |

All 24 event traces show two contacts on the canvas, the requested order of pointerup events, and movement from the surviving pointer. The first plain Sol app and second previous Sol app both stopped following the first finger when the other finger lifted. They passed the earlier simultaneous release test. Metadata and generated HTML match study 98. These are the same two generations per model per arm. Previous guidance used fallback after a lookup failure. No new generations, physical devices or visual votes. Edge used emulated touch at 1280 CSS pixels.

The two galleries were checked at 390 and 1280 CSS pixels. All 384 plotted positions matched the original measurements across panels, steps, widths and release orders. Temporary ballot checks exercised submission and retry. Python scripts use sibling studies 98, 94, 63 and 58, Edge and Playwright. Run release.py per arm, then build.py and qa.py per gallery. The hub supplies submission.
