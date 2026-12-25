# Angular editing and startup checks · 2.17.86 candidate

[Local package](UX-Instinct-v2.17.86-candidate.zip) · [Shader diagnosis](../research-345/README.md) · [Initial Pinwheel study](../research-341/README.md)

A rendering failure in two independent WebGL builds motivated a conditional check for matching uniform precision, first draw and picking. A disabled button with an ID shared by an SVG symbol motivated distinct checks for keyboard and pointer sending. The instruction preserves multiline input and IME composition. Both changes are limited to the angular editing path. This candidate has not been globally installed or tested in hosted generation.

Run python build.py against 344, python -m unittest discover -s release, python exercise.py and python integration.py UX-Instinct-v2.17.86-candidate.zip. All 200 package tests and 17 installation cases passed. The historical comparison found no changes in 81 prior prompts. Pinwheel 343 measured 2.17.84. SHA-256 126cdf568589d839fb3ee0ea2fd97689dec294183206e4fe4008c8397df66cac.
