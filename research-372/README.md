# Errata · Undo and Redo across stories

[Open the comparison](http://127.0.0.1:48731/372/Review). Each pair contains the earlier study 355 builds. This follow-up adds no independent generations.

Edit the manuscript, then start an author message. Do both on a second story too. Go back to the first manuscript and press Ctrl+Z once. Revisit the second story before returning to the first and pressing Ctrl+Shift+Z. Close the page and reopen it. The replay shows all eight observations.

All four assisted editors undid the first manuscript edit, kept both drafts and the second manuscript intact, then restored the intended edit with Redo. All four controls retained their text after switching but Undo left the first manuscript unchanged. Those controls could not demonstrate a valid Redo because nothing was undone. All eight had the expected final text after reopening. Checking only the final value would have missed every lost Undo.

split.py collects the native traces in isolated contexts, including exact full-text values. split_gallery.py builds the blind gallery. audit.py --live checks the source hashes, scenes, replay count, standalone tabs and fullscreen results. Browser tests use Edge, Playwright and Pillow. The voting smoke test uses a temporary database.
