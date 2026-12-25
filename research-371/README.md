# Foldline revision comparison

[Open the four pairs](http://127.0.0.1:48731/371/Review)

Each pair compares independent generations with 2.17.92 and 2.17.93, matched by model and run number. Both use automatic activation. The only added cue asks the model to keep the cumulative drag while limiting the displayed angle.

All seven running apps succeeded without crossing the stop. At 12° and 24° past closed, the four earlier builds missed all eight returns by 12° to 27°. All three running new builds returned exactly on both paths. The fourth failed to start. Counting availability, 3/4 new builds and 0/4 earlier builds passed both. These are repeated measurements on one task. See study 367 for controlled edits.

test_revisions.py checks 11 replay views per side on desktop and phone, plus standalone tabs. allFull.py checks fullscreen. The ballot smoke test used a temporary database.
