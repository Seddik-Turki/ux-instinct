# UX Instinct 2.18.28 candidate

The 2.18.27 router gave the Leafpress brief a chat-only cue. In a 3D app, dragging a flap, wing, leaf or panel about a fold or crease is a rotation around a fixed line. Recognize that phrasing with the existing context and exclusion checks. A separate fix recognizes the plural in “editions of both texts” when checking for writing restoration. No shortcut, styling or reference text changed.

Archive SHA-256 428fff2216b864a882ea56a9119f1e107f3c877a56a2ec1f005eb7bf35ef9f99. Local candidate. No global installation.

Run pack.py with study 487 alongside, then python -m unittest discover -s release, integration.py UX-Instinct-v2.18.28-candidate.zip, regress.py and activation.py. All 251 tests passed. Integration covered 13 briefs and four exclusions in a disposable workspace. Historical inline output was unchanged across 121 prompts. The ten synthetic routing probes in activation.json include four positive examples and six negative examples for angular editing. They exercise known vocabulary and are development checks. They cannot establish recall on unfamiliar requests.

Study 488 freezes the original triggering brief and tests two guidance lengths with both models. The optional excerpts are supplied by the benchmark, not an automatic part of the installed inline hook.
