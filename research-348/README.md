# Pinwheel · Editor diagnostic

[Try the original and repaired copies](http://127.0.0.1:48731/348/Review) · [Unmodified benchmark](http://127.0.0.1:48731/347/Review) · [Four diagnostic traces](symbols.json)

Type in both fields and choose Reopen for that side. Try the button. If disabled, press Enter. Full screen keeps your working copy. The new tab arrow starts fresh.

One 347 build reused two SVG symbol IDs on form controls. symbols.py derives four copies from the same hash-verified original and changes only the selected symbol IDs and corresponding use references. In fresh offline Edge contexts the raw copy recovered chat only and left Send disabled. Prefixing the brief icon ID restored the brief alone. Prefixing the Send icon ID restored the button alone. Prefixing both restored both. The two copies in the gallery compare the original with the combined edit. The diagnostic does not fix cross-field Undo. Votes here are separate from skill evaluations.

Run symbols.py, gallery.py, live.py and ../review-hub/fullscreen_test.py 348 with offline Playwright and Pillow. live.py tests both restored states and sends one message per side. The served pages run in opaque sandboxes and use simulated storage. The original outputs are unchanged.

## Earlier validation

prior.py runs the newer oblique, boundaries and arrows probes on the four earlier 343 assisted builds. All four passed the complete post-send history sequence via shortcuts and document commands. Three usable viewers grouped held arrow movements as one undoable edit and preserved caret editing. The fourth had a startup failure. Oblique tests recorded 21°, 53.7° and 1° outward travel. All three returned to their original angles. The 1° case fell below the motion threshold, so the closed-path test was inconclusive there.
