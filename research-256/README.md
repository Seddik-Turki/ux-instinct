# UX Instinct 2.17.58 candidate

[Archive](UX-Instinct-v2.17.58-candidate.zip) · [Live demonstration](http://127.0.0.1:48731/255/Review)

The automatic 3D drag reminder now includes a canvas that shifts while keeping its dimensions. Check the grab on movement and release. The optional continuity reference explains the anchor calculation and a regression test. The Switchyard automatic hook produced 1,245 characters, one fewer than 2.17.57. The earlier Floret and Nightjar prompts returned identical guidance.

The 163 unit tests passed, along with 13 installation briefs and four exclusions in a temporary project. Both candidates passed 45 venue checks and gave identical results on 80 editor prompt combinations. These are development checks. Studies 253 and 254 used the previous version. Study 255 tests a local code change. No newly generated app has been scored on this candidate. No installed skill was changed.

Run build.py and python -m unittest discover -s release, then integration.py UX-Instinct-v2.17.58-candidate.zip, venue.py and pressure.py 252 256. SHA-256 d74005de38b56f438ca8b258e7cb5ef8a533c604b150dda00c0ade1733d92b15.
