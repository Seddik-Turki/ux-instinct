# Folio · independent writing edits

[Open the comparison](http://127.0.0.1:48731/430/Review). Choose Link tab for A. Change Story in the original, then Production notes in the second tab. Return to Story and try Ctrl+Z and Ctrl+Shift+Z. Repeat on B. Use Replay tests to see the two original tabs and a fresh visit. Full screen preserves the live editor. New tab starts a separate project.

## What changed

Both sides use the flap revision from 429. The only additional changes concern writing and editions. The prototype identifies the initial edition consistently and stores story and notes histories separately under each book and edition. A storage event updates the field that changed. The other editor keeps its selection and Undo target. Base edition IDs are stable so opening a second tab does not duplicate the two starter editions. This is a hand-edited test of one design, separate from the frozen model benchmark.

| What was visible | Prior implementation | Revised |
|---|---|---|
| After writing in both tabs | Each saw its own edit | Both saw both edits |
| After Undo in the original | Neither edit visible there | Notes remained |
| After Redo and reopening | Story only | Both edits |

This differs from 428 because Undo and Redo made Story the last field written. Native Edge and the linked comparison agreed on the live steps. The reverse-order test added a left flap drag and a message before closing both tabs. On reopening, both edits were present, the angle was 24.2° and the message appeared once. Saving an edition, adding more notes and restoring it preserved the original two changes through a second reopen.

In a separate replay of the 428 originals, the first assisted Astra build preserved Story 71 under Other tab draft. Using Restore brought that story back and replaced Notes 82. These results distinguish a recoverable alternate edition from keeping both edits in the working copy. We did not exhaust every route to recovery.

## Scope and reproduction

Sequential edits to distinct fields, same browser, same edition. Simultaneous changes to one field, concurrent edition restores, storage exhaustion, and network sync are untested. Field histories can grow in storage. The prototype does not guarantee local-only Undo for several people editing one field.

Run recovery.py for the original builds. For the matched pair run make.py, exercise.py, reverse.py and review.py in a clean copy with adjacent studies. With the local review hub running, run linked.py, verify.py and ../research-428/responsive_full.py 430. Both sides passed full-viewport checks and independent tab checks at widths 390 and 1280. All 36 replay images matched their sources across both widths. Edits survived entering and leaving fullscreen.
