# A two-pixel move during a resize

[Review eight pairs](http://127.0.0.1:48731/245/Review) · [Measurements](results.csv) · [Protocol](protocol.md) · [Test a local fix](http://127.0.0.1:48731/246/Review)

At 1280 pixels wide, drag the blue item 45 pixels right and 21 down. While holding, narrow the viewport to 1040 pixels. Move two more pixels and release. Repeat at fixed width in a fresh browser context. The replay displays original screenshots at the preview, resize and tiny movement steps. Click a capture to enlarge it.

| What happened | Without | With |
|---|---:|---:|
| Comparable drag previews and trusted final pointer events | 8/8 | 8/8 |
| Large jump on release | 6/8 | 2/8 |
| Returned to the original position | 0/8 | 3/8 |
| Committed a move that could be undone and redone | 1/8 | 5/8 |

A large jump means more than 0.75 m and more than three times the fixed-width distance from preview to release, excluding return to the initial pose. Cancellations count separately. Undo and Redo can correctly replay an unintended jump, so these columns describe different properties. The quantities use rounded X and Z coordinates in the displayed inventory. World-space continuity is one reasonable goal. Keeping an object exactly under a fixed pointer can produce a different outcome when the camera projection changes.

These are archived study 218 and 227 apps. No generation was repeated for this diagnostic. Run drag.py 218 and drag.py 227, then report.py and compare.py. The gallery verification covered 448 rows, 192 capture placements, enlarged views, Escape and keyboard replay at two widths. A disposable server tested the ballot.
