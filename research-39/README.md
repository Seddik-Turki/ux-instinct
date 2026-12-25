# Round 39 · Interruption and recovery

Open [Recovery.html](Recovery.html) in Edge. The two panes start from one saved recipe. Choose separate edits, then save the panes in either order. Reopen. Try conflicting edits and check the recovered copy. Use sample text only. The demo persists the sample in browser storage. Reload after resetting the example to clear previously recovered examples.

This is a hand-written illustration. It uses one changed range per version, segmented by grapheme cluster. Adjacent or overlapping edits preserve a copy. It cannot infer intent across repeated phrases or handle rich text. Without a segmenter it preserves competing text separately. Locks serialize writes when available. The fallback is for this single-page demo. It cannot coordinate separate windows.

## Evidence

[Manuals.md](Manuals.md) lists the public sources and retrieval scope. The browser probes use the original generated Round 38 pages in separate offline Edge contexts. No changes to the frozen 2.12.2 score.

- Both models and both repeats with the skill preserved edits made after another tab's save finished. In all eight guided trials with confirmed overlap, one edit was absent on reopen. Both tabs had initially received distinct text. We tested both input orders and required timestamp evidence that both inputs preceded the first observed write. Controls with synchronous saves did not always satisfy that condition. No unpaired claim of superiority follows.
- All four guided messenger revisions sent on plain Enter at 390 px. All retained newline at 1280. The four controls retained newline at both widths. Both groups retained modified send shortcuts. This motivates honoring the existing keyboard setting across widths.
- The supplemental drag test samples the canvas before, during and after a touch drag interrupted by pointer cancellation. Either rollback or keeping the last angle can be legitimate. Check that unpressed mouse movement leaves the view stable and keyboard orbit still works.

Use the files ending in -same-document.json, -forward-reopen.json, -reverse-reopen.json and -drag.json. The first delayed-event experiments and the earlier post-cancel-only samples are superseded. Ignore them when computing results.

## Reproduce locally

Run node merge.test.cjs and use Python with Playwright and Edge for demo.py. With research-38 alongside, parallel_edits.py, close_tabs.py and drag.py collect any missing evidence. For a new repetition use a separate directory to preserve previous observations. The manual scan assumes the local public archive. No downloaded texts are part of the skill.

The 2.13.0 candidate modifies chat and edit guidance plus reference text and tests. Build with python build.py --package alongside the previous frozen release and local routing suites. The candidate passed 54 unit tests. See Round 40 for behavioral replay. It has not been installed.
