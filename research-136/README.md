# Bayline · Keyboard input during a drag

[Blind comparison](http://127.0.0.1:48731/136/Review). Pick a design first. Expand the task to replay measured coordinates and try dragging. Submit saves votes locally.

A new test of the original eight builds from 117, two per condition on Astra 6.3 and Sol 6.2. The assisted group used 2.17.18. These results do not measure the latest candidate.

| Behavior | Without | 2.17.18 |
|---|---:|---:|
| Plain · Uninterrupted path and endpoint | 4/4 | 4/4 |
| Plain · Plus Undo and Redo | 0/4 | 4/4 |
| Plain · Clean cancellation | 0/4 | 0/4 |
| Right · Uninterrupted path and endpoint | 2/4 | 4/4 |
| Right · Plus Undo and Redo | 0/4 | 4/4 |
| Right · Clean cancellation | 0/4 | 0/4 |
| Undo · Uninterrupted path and endpoint | 4/4 | 4/4 |
| Undo · Plus Undo and Redo | 0/4 | 4/4 |
| Undo · Clean cancellation | 0/4 | 0/4 |
| Escape · Restored and stayed cancelled | 2/4 | 4/4 |

Each trial starts with empty history. Drag the kiln, press a key with the button held, keep dragging, release, undo once and redo once. Compare the displayed coordinates of every object with the same drag without a key. A clean cancellation restores all objects and leaves no trace after Redo. During a drag, Ctrl+Z may reasonably cancel or be ignored. Both outcomes are listed. A clean cancellation is expected for Escape.

Both unassisted Sol builds moved the kiln when Right was pressed during a drag. Both then missed Escape cancellation. Their Astra counterparts passed these two checks. None of the four unassisted builds restored the starting coordinates with Undo after a plain drop. The four assisted builds kept the same endpoint across plain, Right and Ctrl+Z trials and cancelled on Escape. With just two runs per model, this identifies a regression case to keep, without ranking the models.


Verified 448 replay rows at two widths. The separate live arrow check moved the kiln in 16/16 panels. The preview has additional interruption controls. The measurements used the original apps. Scripts depend on adjacent studies. No ballots included.
