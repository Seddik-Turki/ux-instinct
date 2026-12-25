# UX Instinct 2.17.61 candidate

[Local archive](UX-Instinct-v2.17.61-candidate.zip) · [Keyboard comparison](http://127.0.0.1:48731/262/Review)

This build keeps the inventory routing from 2.17.60. The 3D cue now explicitly addresses focus after a canvas click, a list click and Tab. For shifts and resizes it asks for a new floor projection of the last pointer and preservation of the current pose. The optional reference keeps cancellation as a fallback when a valid projection is unavailable. It also describes testing the actual keydown target and two successive layout shifts. No new visible controls are requested.

The new cue is 1,233 characters on Footlights and Switchyard. Footlights originally missed the keyboard clause and received 830 characters in 2.17.58. The exact earlier Floret and Nightjar guidance is unchanged. All 169 unit tests passed. The temporary installation handled 13 positive prompts and four exclusions. Regression checks passed all 45 venue cases, 56 inventory variants and 24 additional routing examples. These are development tests. The original 2.17.58 benchmark and the manual fix are separate evidence. No generated app was scored under 2.17.61.

Reproduce with build.py followed by python -m unittest discover -s release, integration.py UX-Instinct-v2.17.61-candidate.zip, venue.py, challenge.py and cases.py 263. SHA-256 456a973fa6fc92d2bffa0d34b563a823d56ba08b5bd2b14a7bc3f0300fb7fbaa. Not installed.
