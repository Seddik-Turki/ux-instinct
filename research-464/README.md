# Keep the grip when the page scrolls

[Try the two versions](http://127.0.0.1:48731/464/Review). Replay tests show short and long page shifts, Escape before release and an ordinary drag with no scroll. Use a scrollable viewport for the manual test.

In this isolated Foldline app the previous pointer sample was in the old canvas coordinates. trial.py adjusts the previous sample and grab offset to a common local coordinate system. It does not prevent the wheel default. Original generation scores stay untouched.

Two runs each of four paths per implementation. Scrolling 99 px, then moving one pixel changed the angle by 63.5° in the original and 0.1° after correction. A 45 px shift changed it by 51.4° and 0.1°. The no-scroll control moved by 0.1° on both sides. All corrected reverse motions matched the control. Normal release persisted the resulting angles. Escape restored the initial pose despite a late movement. The other wing never moved. See metrics.json for path, page offset, original and corrected one-pixel change and whether reverse motion matched the stationary condition.

results.py checks original hashes, recorded wheel and pointer events, screenshots, sibling, release and reopening. publish464.py created the blind page. verify.py checked both live versions at two widths, fullscreen with a draft, fresh tabs, keyboard replay navigation and 224 image/caption comparisons. Tests ran in desktop Edge on one original implementation. This change addresses translation. Changes of camera, scale or transforms can require recomputing the projection.
