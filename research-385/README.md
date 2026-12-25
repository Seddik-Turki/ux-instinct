# Pendular interruption study

[Compare four pairs](http://127.0.0.1:48731/385/Review). Open either live app in a new tab or fullscreen. Replay shows the recorded steps. Submit saves votes locally.

This is a follow-up to round 382 using the same eight builds (two each per model and condition). See protocol.md and results.csv. Each app ran in three fresh contexts with an unfinished label and a separate draft. The first drag was committed and undone. The second was interrupted by switching tabs, pressing Tab or pressing Escape, followed by more pointer movement and release.

* All four unassisted apps lost the draft on the first Undo and left the scene changed in all three contexts. Second grabs ended 28–39° from the starting position.
* All four assisted apps restored the first pose, preserved both texts, and cancelled the second drag with zero measured drift in all three contexts. All 11 eligible Redo checks succeeded. In one Tab test focus returned to the scene group. A separate refocus.py run verified Redo from that group. The original skip remains recorded.
* Reopening checks measure unsaved state. Three controls require explicit label saving, which worked in round 382.

Use Edge with Playwright and Pillow. See interrupt.py, calibrate.py, results.py and gallery_build.py. Native focus emulation was disabled for tab transfers. Window blur was observed, document hiding and suspension were not. After the forms opened, both Astra controls needed a 118 px vertical adjustment to reach the arm. One Sol run needed document scrolling for the final text capture. Initial attempts remain in captures and corrected runs in calibrated. No app code changed. These are repeated measures on eight samples.

QA covers 528 replay images and captions across two widths, live tabs, fullscreen and isolated ballot submission. See revision-checks.json, tabChecks.json, allFull.json and fullscreen-check-385.json.
