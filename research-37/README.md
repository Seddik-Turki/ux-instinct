# Round 37 · High-density rendering

Open Review.html locally to compare the two Sol revisions of the same Astra draft. Rate design before reading the task. A high-density display will make the difference easier to see. CSV contains the answer key. The review kit has a separate Start.html linking the broader benchmark and diagnostics.

## After voting

This is one targeted replay on a known failure. The new skill preserved display resolution while maintaining a separate selection map. At a device pixel ratio of 2, the draft and 2.12.2 both allocated 606 pixels across a 303 CSS pixel viewport. The prior 2.12.1 revision allocated 303. Both versions selected all 20 sampled interior points at standard density and all 20 in 2× emulation. Five eligible points per part were sampled after comparing visible and hidden pixels. The test chooses new interior positions in each rendering. Hammer checks start at 390 and 1280 CSS pixels, then spring checks run after resizing to 920 and 520. These are correlated probes of one app, with no physical device test.

F entered and exited native fullscreen, Shift+F stayed inactive, and tree selection, dragging, hide and reassembly still worked in offline Edge. The ordinary-density opening screenshot drift fell from 6.164% to 4.719% at 390 and from 3.858% to 3.240% at 1280. Drift uses an RGB channel threshold above 16. It measures similarity to the draft. Human design preference remains open.

Automatic selection in the harness added 1,442 characters. Both arms received skill guidance. The unassisted control for this task is part of Round 33. The hand-edited Round 35 diagnostic was excluded. Version 2.12.2 passed 52 package tests. This local candidate has not been installed or published.

## Recheck

Keep the sibling folders together. Unpack UX-Instinct-v2.12.2.zip into research-37/release so package is directly under release. Use Python 3.12, Edge, Playwright and Pillow. Run python audit.py, python review.py and python verify.py. In a scratch copy use python -X utf8 followed by density.py, hidpi.py, isolate.py and escapement.py skill. Then run lab.py escapement, drift.py and compare.py. Browser tests require no hosted calls. Running pilot.py for missing trials invokes hosted Codex. The broader review kit is distributed separately.

Candidate SHA-256 is 201e7d9d07f24e64cc9bc01dcc934069bc861ecce3f98bda33ca4c8d8d1b0449.
