# Footlights · Page movement during a 3D edit

[Four interactive comparisons](http://127.0.0.1:48731/257/Review) · [Protocol](protocol.md) · [Shift data](shifts.csv) · [Other outcomes](results.csv) · [Usage](usage.csv)

Eight new apps on the same synthetic theatre brief, two runs per arm and model, reversing order. Astra 6.3 and Sol 6.2. Frozen 2.17.58 emitted 830 characters from the automatic inline hook. It recognized interrupted drags but missed keyboard selection because scenery preceded inventory. No prompt correction or companion design skill. One control linked incompatible shaders and displayed a fallback. Its outcome remains in the gallery and its unavailable measurements are blank. The denominator below is always four generated apps per arm.

| Outcome | Without | With |
|---|---:|---:|
| Rendered | 3 | 4 |
| Held position within 0.15 m after page shift and release | 3 | 1 |
| Held position relative to a matching two-pixel gesture after shift | 0 | 1 |
| Cancelled on either page shift | 0 | 3 |
| Jumped after shift and two more pixels | 3 | 0 |
| Jumped on resize | 3 | 0 |
| Right moved piece from stage | 3 | 2 |
| Right moved piece from inventory | 3 | 2 |
| Both paths with Undo and Redo | 1 | 1 |

Cancelling avoids a jump but discards the preview. One assisted Sol build instead remapped the previous pointer and maintained the pose. When a 52 pixel shift was followed by a shift to 26 pixels above the starting position, it matched the stationary gestures throughout. Both camera arrow mappings and missing focus can explain failures to move the selected piece. This comparison tests a preferred direct manipulation convention. It does not measure design quality.

The HTML text check flagged no overlap in seven widths per running app. The canvas probe saw text in 36 observations across three apps, without flags. Apps with no measured canvas glyphs are not proof of legibility. The measurements cover rendered text bounds and exclude some compositing effects. Median uncached input was 7,490 vs 10,102 tokens. Median output was 14,333 vs 15,469. Failed command attempts in hosted runs remain recorded.

Use scout.py, layout.py, exercise.py, shift.py, labels.py, resume.py and double.py on runnable builds only. The first Astra control has no stage. Run report.py, shift_report.py, audit.py, costs.py and compare.py. verify.py checked 688 replay rows at two widths, including unavailable rows and 304 screenshot placements. ballot_test.py used separate storage. The two local repairs have their own galleries for [shader startup](http://127.0.0.1:48731/261/Review) and [keyboard focus](http://127.0.0.1:48731/262/Review). Neither counts toward the scores above.
