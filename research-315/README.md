# Redo after cancelling a drag

[Interactive comparison](http://127.0.0.1:48731/315/Review) · [All measured trials](scores.csv)

Select Iris, tap Right twice, undo once, drag and press Escape. Continue moving before releasing. Redo should bring back the second arrow movement. Undo and reload to check the first step persists. The second test transfers focus to a temporary, empty frame while dragging and verifies a trusted window blur. Escape can exit fullscreen first, so use the normal preview for the Escape test.

The live pairs use the same controls and corrected apps as 310. Results cover 12 distinct Canopy apps from 307 and 310. Both assisted groups passed both sequences in all four apps. All four controls moved with Right and started a drag, but none restored the first tap on undo or rolled the preview back on cancellation. This is an end-to-end result. Missing initial undo means these trials cannot isolate loss of redo alone.

Use cancel.py 307 and cancel.py 310 to measure any uncaptured cases. compare.py checks the app hashes and browser events. verify.py checks all 320 replay rows at two host widths. Both sides also passed fullscreen and standalone-tab checks, and the submission test used a temporary inbox.
