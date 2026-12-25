# Rackhouse · Interrupted drags · Study 94

[Without vs current](http://127.0.0.1:48731/94/Review) · [Earlier vs current](http://127.0.0.1:48731/94/Revision)

Both galleries reuse the same four current builds. For blind voting, finish both before revealing. Use Submit votes on the local site. Standalone copies keep votes in the browser with CSV backup.

Choose Solo. Move the middle shelf up, release, then press Ctrl+Z. Open the task and arm Simulate focus loss. Drag the shelf down by at least 22 pixels and keep dragging. Release. Did it return to its original height? Ctrl+Shift+Z should restore the first move. Repeat from a fresh state with Release capture. Each side is armed separately by the same button. A status above each frame reports which event fired. No capture to release means the app had no captured pointer at that point. Check that you grabbed the shelf.

## Observations
Each cell counts builds. Two generations per model (Astra and Sol) for the same synthetic shelving prompt. Studies 87 and 88 supplied 12 existing files. Study 94 verifies their hashes and applies new tests. The latest candidate 2.17.4 emits the same inline text as the revised group for this prompt.

| Check | Plain | Earlier | Current |
|---|---:|---:|---:|
| Return to original height after simulated window blur | 0/4 | 4/4 | 4/4 |
| Return after browser pointer capture loss | 0/4 | 4/4 | 4/4 |
| Keyboard undo available and redo survives both tests | 0/4 | 2/4 | 4/4 |
| Next drag works after recovery in both tests | — | 4/4 | 4/4 |
| No browser exceptions | 4/4 | 3/4 | 4/4 |

The earlier Sol run 2 has a known startup gradient error. Height checks still ran, so its numbers alone cannot establish a usable scene. No human preference is inferred. This tests interruption recovery on one task, not generalization to a new app.

## Method
Offline Edge at 1280 × 860. Each run changes the middle shelf, undoes using the keyboard if available or starts a fresh instance, then drags in the opposite direction. Verify a changed preview before the interruption. Either release the pointer through its real owner and verify trusted lostpointercapture before pointerup, or dispatch a synthetic blur on window. Move twice and release. Compare all three displayed heights during interruption and after release. Test redo only when keyboard undo worked. Test another drag only from the original height. Empty CSV cells mean untested. The focus test does not switch OS windows. No physical phone or tablet was tested.

The live galleries were checked at 390 and 1280 pixels with Submit enabled after a design choice. Both interruption controls were exercised in the first pair of each gallery. The scripts reference the existing local study folders. Both standalone HTML files work independently of the scripts.
