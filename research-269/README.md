# UX Instinct 2.17.62 candidate

[Candidate package](UX-Instinct-v2.17.62-candidate.zip) · [Frozen study](http://127.0.0.1:48731/264/Review) · [Keyboard focus](http://127.0.0.1:48731/267/Review) · [Picking](http://127.0.0.1:48731/268/Review)

The automatic 3D inventory cue now scopes arrow movement to the focused object or canvas, excludes camera buttons and asks for rendering and picking checks. It retains the label and layout guidance. The optional reference explains how to distinguish shader errors from device support, verify hit testing and exercise camera focus without adding UI.

Run build.py, python -m unittest discover -s release, venue.py, challenge.py, cases.py 269 and integration.py UX-Instinct-v2.17.62-candidate.zip. All 171 tests passed. Routing passed 45 venue cases, 56 inventory variants and 12 challenge cases. Temporary installation passed 13 positive and four negative prompts. The venue cue measured 1,232 characters, down from 1,233. The package was not installed globally. No fresh app generation has been scored with this candidate. Round 264 used 2.17.61 and the fixes were local interventions.

SHA-256 19ec06bbacd9faa118fe0bfb255df5953ea04103336fd62d8c173ba71b40c4da.
