# Two tabs, one door

[Blind comparison](http://127.0.0.1:48731/472/Review) · [Blind revision comparison](http://127.0.0.1:48731/472/Revision)

Use Full screen A or B to keep live state, New tab for an independent view, Link tab for shared practice data, and Replay tests for the actual recorded sequences. Submit stores votes locally.

The 12 unchanged study 462 apps share a brief. There were two generations per arm from each of Astra 6.3 and Sol 6.2. This adds interaction measurements, with no human preference claim. We compared hovering with holding a drag while moving the same door one degree in another tab. Both conditions return to the first tab and move the pointer five pixels farther. The second tab closes first.

| Measured result | Plain | 2.18.18 | 2.18.21 |
|---|---:|---:|---:|
| Right arrow changed the intended angle by one degree in tab 2 | 4/4 | 4/4 | 4/4 |
| First tab showed the new angle on return after hover | 0/4 | 4/4 | 4/4 |
| Fresh visit kept the angle after hover | 2/4 | 4/4 | 4/4 |
| Fresh visit kept the angle after actual interrupted drag | 0/3 | 4/4 | 4/4 |

One plain renderer failed and its controls still worked. Its inert movement is excluded from the actual drag denominator. In two plain apps the hover path kept the other edit on reopen while the drag path lost it. Both paired repeats matched at every recorded angle. The other working plain app lost the edit in both paths. Right-door angles stayed fixed. The measured outputs are values displayed by the application. They do not prove rendered geometry matches those values.

Use trial.py, repeat.py, evidence.py and summary.py with offline Edge and Playwright. Scores require real visibility changes, trusted events and the established per-app keyboard path. The browser harness dispatches input separately to each page. It does not simulate two physical users. The original frames and metrics.csv remain local. comparison.py builds fresh pages. steps.py, steps.py Revision, ballot_test.py and verify.py checked the two galleries, 288 embedded images and captions, both sides at narrow and desktop widths, desktop fullscreen, independent tabs and disposable voting. One known earlier app history exception during gallery text entry is recorded separately.

## Which event overwrote the edit?

isolate.py compared no further input, release in place, and move five pixels then release. It recorded storage digests and fresh angles separately. In the first plain Astra build, 49° survived closing and a stationary release. After movement, storage changed before release and reopened at 32°. In the first plain Sol build 69° survived closing without release. Storage changed on release, reopening at 57° after a stationary release and 55° after movement. Neither stale preview showed the correct value on return. A check at only one event would miss one failure. See isolate.log and the six traces under isolate/.
