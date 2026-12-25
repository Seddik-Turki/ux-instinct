# Block · Study 74

Open Review.html in Edge or Chrome with a mouse and keyboard. The design is identical on both sides. Use Solo. Drag Ruby right and release, then press Ctrl+Z. Drag left, keep holding the mouse button, press L and move the mouse again. Release and press Ctrl+Shift+Z. Look for the original rightward move. Use Reopen for a fresh attempt. B simulates blur and P simulates pointer cancellation. L requests real pointer capture release. Use Escape as a comparison. Export the ballot before moving the file.

## What happened

The two archived 3D editors from study 67 both stopped the drag. In the Sol editor, losing capture, receiving pointer cancellation or blurring the window committed the preview. That erased the previous redo. Escape worked. The Astra editor rolled the preview back in all four situations.

Review compares the original Sol implementation with a manual two-line change to its interruption handlers. Both received identical test shortcuts. No new model was run. The reveal identifies the changed side. There are no human votes yet.

At both widths the changed editor restored the starting pose on all four interruptions, kept redo available and allowed a new committed drag to replace the old redo branch. The original Sol version passed 2 of 5 scenarios per width. Astra and the manual revision passed 5 of 5 per width. These are repeated checks of two existing outputs and one patch. They do not estimate the effect of new guidance.

## Evidence

Edge ran offline at 390 and 1280 CSS pixels with mouse input. The browser generated lostpointercapture after explicit release. Blur and pointercancel used synthetic events. Each case starts fresh. The two-pixel tolerance applies to rendered piece centers. Native mobile gestures, OS task switching and arbitrary scene transformations remain untested.

In checks.csv, pose tests the expected pose after interruption or release, stopped tests for stray motion, redo checks the previous move or the new committed branch, undo checks the final return to the initial pose, and others checks the two untouched pieces. In traces.json each frame array records start, first commit, undo, second preview, interruption or commit, late movement and release, redo, final undo.

candidate.md proposes a rule for reversible edits. The installed skill is unchanged. Review.html runs standalone. The scripts reference the local research archives from earlier studies and require those archives to run.
