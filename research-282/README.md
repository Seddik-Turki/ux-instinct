# Strata · losing focus during a keyboard edit

[Extended interactive comparison](http://127.0.0.1:48731/282/Reopen) · [Original keyboard comparison](http://127.0.0.1:48731/282/Review) · [Results](results.csv)

These are supplementary trials of the twelve existing builds from 270 and 275. Both pages compare the four unassisted controls with four 2.17.64 apps. Reopen includes the extra reload trial. Use one gallery for voting to avoid rating the same pair twice. The CSV includes the four earlier assisted apps as a third group.

Click the planet and press Right four times without releasing. Move focus into another frame and release it there. Return focus. Tap Right, undo twice, then redo twice. A separate trial instead reloads immediately after returning. An instrumented window sees four trusted keydowns, blur and focus, without a release reaching the original scene. The new tap starts with repeat false. An initial attempt using a second headless tab produced no blur and was discarded before scoring. This models a focus interruption within the browser. It does not demonstrate OS window switching.

| Passed out of four | Control | Earlier skill | 2.17.64 |
|---|---:|---:|---:|
| Ordinary hold, tap and separate undo | 0 | 1 | 4 |
| Same history after focus loss | 0 | 0 | 4 |
| Reload after interrupted hold | 2 | 0 | 3 |

Persistence was optional in this brief. The lost release exposed a distinction between live history and durable storage. One earlier assisted build reverted its position when focus changed. One later Sol build retained the move in memory and lost it on reload. The [local repair](../research-283/README.md) stays separate from these scores.

Run interrupt.py and recovery.py with 270 then 275. Run publish.py to reproduce the two immutable review files. Use verify.py, live.py, visual_test.py and ballot_test.py against Reopen. The original hold trace is shared with study 277. Recorded trials use original bytes and fresh contexts. Live previews use simulated storage.
