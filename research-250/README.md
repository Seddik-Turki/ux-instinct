# Quick arrow turns

[Eight interactive pairs](http://127.0.0.1:48731/250/Review) · [Recorded coordinates](results.csv) · [Camera and object alternatives](http://127.0.0.1:48731/224/Review)

All 16 original Orbit Hall and Kiln builds reached the same displayed coordinates with overlapping keys as with separate taps at every sampled stage. All eight controls and seven assisted builds moved the clicked piece on each keydown. The remaining app deliberately mapped canvas arrows to the camera and inventory arrows to the object. Review the screenshots in pair four. Study 224 compares the two mappings directly.

One of eight controls and seven of eight assisted builds moved the piece, then returned to the initial pose within three Undo presses and recovered the last pose via Redo in both conditions. These are archived builds from studies 218 and 227. They predate the current candidate. No additional rule about overlapping arrow keys was supported. This test covers event order with time for captures between events, without auto-repeat or hardware timing claims.

Run keys.py 218 and keys.py 227. For one Kiln build the original page parser captured a previous position from the announcement region. Run direct.py 227 show2-sol-nudge and correct.py to compare the two readings on the same events and use the visible inventory. The first files remain in initial. Run report.py and compare.py. verify.py matched 512 table rows and 192 image placements at 390 and 1280 pixels and checked replay arrows. ballot_test.py verified saving with a separate database.
