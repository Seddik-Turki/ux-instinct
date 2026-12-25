# Soundcheck · Recovering an interrupted drag

[Plain vs revised](http://127.0.0.1:48731/109/Review) · [Earlier vs revised](http://127.0.0.1:48731/109/Revision)

Rate the design before opening the task. Step through the four recorded positions or choose Release capture and drag an instrument at least 22 pixels in either demo. The button arms both sides. Then drag normally and try Undo. Submit votes on the site. Standalone galleries retain browser ballots independently.

All 12 original stage planners from study 98 were tested at 1280 CSS pixels in Edge. Each drag first moved only the drums. The harness then called releasePointerCapture on the actual capturing element and continued moving the pointer before releasing the button. Trusted pointer events confirmed capture, loss and release in that order.

| Recovery | Plain | Earlier | Revised |
|---|---|---|---|
| Returned to start before and after pointer release | 0/4 | 0/4 | 4/4 |
| Next drag worked, undo restored the original position | Skipped | Skipped | 4/4 |
| A second interruption preserved redo | Skipped | Skipped | 4/4 |

The follow-ups require rollback to avoid testing at stale coordinates. The earlier apps used a fallback after failed routing lookups. Two generations per model and arm from one synthetic brief. No new model samples or physical mouse disconnection. Releasing capture is a controlled interruption. The user may intend a different behavior in another application.

The galleries reuse these exact apps and show coordinates at the start, during the drag, after losing capture and after releasing. At 390 and 1280 CSS pixels, 128 panel states matched their source measurements. Temporary ballot tests covered submission, updates, failure and retry. No visual preferences inferred. Scripts depend on sibling study folders and Edge with Playwright. Count each original file once even when it appears in both galleries.

The live comparison was also tested at desktop width. All 16 side visits across the two galleries reported actual capture release, showed movement beforehand and reproduced each app's recorded rollback outcome.
