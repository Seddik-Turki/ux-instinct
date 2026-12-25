# Panel history

[Compare with plain apps](http://127.0.0.1:48731/484/Review) · [Compare skill versions](http://127.0.0.1:48731/484/Revision)

This keyboard follow-up reuses all twelve frozen Foldline apps from study 483 without new model calls. The same designs may be recognizable. Use Replay tests to switch between the two recorded paths. Each caption shows both angles. Full screen keeps the current app. New tab starts fresh.

Each path focused the left slider, issued one ArrowRight keydown followed by two repeat keydowns and one keyup, then tested Ctrl+Z and Ctrl+Shift+Z before reopening. In the second path, a real second browser tab adjusted the right panel once after the left movement and before Undo. The original tab must reflect the second panel's edit at return and preserve it through Undo, Redo and reopening. We verified trusted key events and tab visibility. These are reproducible browser inputs in desktop Edge. The tests do not measure hardware repeat timing or touch input.

| Builds out of four | Plain | 2.18.25 | 2.18.26 |
|---|---:|---:|---:|
| Arrow movement | 4 | 4 | 4 |
| Single-tab grouped Undo, Redo and reopen | 0 | 4 | 4 |
| Right panel updated on return | 0 | 4 | 4 |
| Both correct on reopen after switching tabs | 2 | 4 | 4 |
| Entire two-tab sequence | 0 | 4 | 4 |

All eight skill-assisted builds handled the sequence. All four plain builds kept focus but failed the single Undo. The paired sequence also exposed stale state on return. The test cannot separate the effect of individual instructions. It uses one app brief and one trial of each path per build.

Run motion.py from this folder with study 483 alongside, then score.py. The motion folder holds individual traces. results.csv summarizes them. The review pages use 16 frames per side and pair. Their linked previews simulate storage while the measured trials used real localStorage.

