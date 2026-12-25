# Bayline · Switching objects during a held key

[Try the comparison](http://127.0.0.1:48731/152/Review). Click the kiln in the list. Hold Right, click the workbench and keep holding. Release and tap Right once, then undo twice. The recorded test follows both objects in metres.

Study 117 provided four matched pairs on one development brief, two per model with Astra 6.3 and Sol 6.2. These are frozen apps generated with no skill or with 2.17.18. Study 152 collected new interaction evidence. We expect the selection change to end the old gesture and the new object to wait for a fresh press. This is an explicit policy for avoiding accidental edits.

| Test | Without | With |
|---|---:|---:|
| Initial hold moved only the kiln | 4/4 | 4/4 |
| Repeats after changing selection left both in place | 0/4 | 4/4 |
| Fresh tap moved only the workbench | 4/4 | 4/4 |
| Undo tap, then undo entire hold | 0/4 | 4/4 |

All eight original-file runs had trusted key events with the expected repeat sequence. Repeats moved the workbench in every unassisted build. The two focus-loss recordings in the menu come from study 146.

Verified 288 replay rows at phone and desktop widths and exercised Submit with disposable ballots. The initial live handoff matched recorded behavior in 15 of 16 panels. The missed initial movement was in a desktop split view. An independent 20-panel click and key trace reproduced one miss with no click or keydown reaching that frame. Its cause remains uncertain. The original test logs are retained. The scripts depend on study 117, study 146 and the local review hub.

The first scroll helper timed out on all eight phone panels and is excluded. Centering the list item before clicking reproduced all 16 outcomes twice. The second centered run logged a trusted click and three initial keydowns at the intended item for every panel. This supports an input delivery explanation for the intermittent miss without proving its cause.
