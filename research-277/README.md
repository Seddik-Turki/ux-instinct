# Strata revision comparison

[Interactive review](http://127.0.0.1:48731/277/Review) · [All 12 unique builds](paired.csv) · [Skill versus control](http://127.0.0.1:48731/275/Review)

The two sides are assisted builds from 270 and 275 restricted to matched model and run. Later revision refers to 2.17.64. The supplementary CSV also includes the four original controls once. A separate direct-click test in 275 covers the unassisted comparison.

In a fresh offline browser context make a drag, release, reload, begin a different drag and reload with the mouse still down. Both unassisted Astra apps persisted their first edit but restored the unfinished second placement. Neither unassisted Sol build nor any earlier assisted build preserved the first release. All four revised builds retained the released position and discarded the preview. Persistence was optional in the original brief.

For the keyboard replay, hold Right through three repeat events and release. Tap once more. Two Undo presses should remove the tap and then the complete hold. Two Redo presses should restore both. Check trusted browser events and positions of all three exhibits. Zero controls, one earlier assisted and all four revised builds passed. The automation generates repeat events without asserting hardware timing.

Run run.py 270 and run.py 275, then repeat.py with the same arguments. Run compare.py and audit.py. The audit checks the same frozen prompt, file hashes and 12 unique originals. Native storage in the recorded tests is isolated per context. Live previews simulate storage. Use verify.py, visual_test.py, live.py and ballot_test.py to check the review page and disposable submission database.
