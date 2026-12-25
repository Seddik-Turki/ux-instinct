# Wings · Does cancellation preserve Redo?

[Interactive comparison](http://127.0.0.1:48731/441/Review) · [Protocol](protocol.md) · [Scores](scores.csv)

Drag the first panel and undo the change. Start another drag, press Escape before releasing, then press Ctrl+Shift+Z. Repeat with another tab. Replay tests includes the harder case where the second tab folds the other panel. For a blind vote use the gallery before reading the results.

All eight working skill-assisted apps from study 437 preserved Redo after waiting, cancelling with Escape or switching to a blank tab. After the other tab edited a different panel, all four revised apps and three of the four earlier apps recovered the original move and kept the independent change through reopening. These are the same outputs as study 437. The only additional evidence is about these interactions. The study does not show how common the failure is in other apps.

The failed case returned the left panel to 33° after undoing a move to 45.6°. The right panel moved from 27° to 38.7° in the second tab. Returning and releasing late preserved the correct angles. Redo then left the left panel at 33°. The right panel persisted correctly. The implementation allows Redo only when the undo record is newer than the newest commit across both panels.

Three diagnostic runs isolated that condition. Opening the second copy without editing it preserved Redo. Committing a right-panel change without the interrupted second drag still prevented Redo. Repeating the original combination reproduced the failure. These controls explain the specific example. They are separate from the 32 primary trials.

Run carry.py then grade441.py with Playwright and Edge. isolate.py runs the additional controls. review441.py builds a fresh gallery only when none exists. steps.py checked all four pairs on both sides at 390 and 1280 CSS pixels, comparing 496 replay captions and screenshot hashes, testing navigation and checking fullscreen and independent tabs at desktop width. ballot_test.py tested partial votes, corrections and retries with disposable storage.
