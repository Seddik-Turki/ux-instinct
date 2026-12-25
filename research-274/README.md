# UX Instinct 2.17.64 candidate

[Package](UX-Instinct-v2.17.64-candidate.zip) · [Label experiment](http://127.0.0.1:48731/273/Review) · [Two editor experiment](http://127.0.0.1:48731/272/Review)

Retains the gallery routing fix from 271. The automatic 3D hint now asks for clear nearby label positions before hiding a badge and for moving the hit area with the label. The optional reference covers orbiting adjacent exhibits, leader lines, checking the vacated position, counting visible labels and verifying a document and a pending chat draft across two tabs. The reference adds no automatic document instructions.

All 174 tests passed, along with 45 venue variations, 12 challenge prompts, 56 inventory cases and 17 temporary installation checks. The 19 spatial prompts and 26 gallery controls retained expected behavior. The Strata hint measures 1,437 characters. These tests check guidance and activation. Neither the historical apps nor the hand-adjusted museum demonstrates an effect of this package on generated designs.

Reproduce with build.py, probe.py, python -m unittest discover -s release, venue.py, challenge.py, cases.py 274 and integration.py UX-Instinct-v2.17.64-candidate.zip. Candidate remains uninstalled. SHA-256 25d1d9744f628bd9b76a54eae354df88eb39cd9d8b7987a0e3c4d69770d6e44d.

The end-to-end archive_check.py runs both packaged hook entry points on 16 archived synthetic briefs. The seven 3D prompts all produced keyboard, label and hit area guidance without a follow-up command. Nine other prompts retained byte-identical cues. Duplicated briefs are regression fixtures rather than independent trials. See archived.json.
