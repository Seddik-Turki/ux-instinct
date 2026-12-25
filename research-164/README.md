# Bayline · Redo after a cancelled drag

[Blind comparison](http://127.0.0.1:48731/164/Review) · [Earlier vs later](http://127.0.0.1:48731/164/Revision)

Tap Right on the kiln. Undo that movement. Drag it left and press Escape before release. Redo should restore the arrow move. Repeat with focus loss, then finish the drag normally. A completed drag starts a new history branch. Finally hold Right through seven keydowns and release before the first Undo.

| Complete sequence | Without | 2.17.16 | 2.17.18 |
|---|---:|---:|---:|
| Tap and undo before dragging | 0/4 | 4/4 | 4/4 |
| Cancel with Escape, redo and cycle | 0/4 | 4/4 | 4/4 |
| Cancel with focus loss, redo and cycle | 0/4 | 4/4 | 4/4 |
| Finish a drag and cycle the new history | 0/4 | 4/4 | 4/4 |
| Hold, undo once, cancel and redo | 0/4 | 0/4 | 4/4 |

The unassisted builds did not undo the initial movement, so their ability to preserve a pending redo was untested. Two still rolled back the drag with Escape. Both skill versions rolled back all four drags after the hold. The earlier version failed to undo the entire hold in one step. Do not count that as losing redo during cancellation.

Study 117 supplies these 12 frozen apps for a single brief on Astra 6.3 and Sol 6.2. These are new tests of older versions. We checked all 48 sequences in Edge using the original apps. A temporary frame caused a trusted focus change. Two initial held-key tests missed the moved object. Their records remain as .initial files. Reacquiring the blue object on the canvas corrected both. The recorded coordinates show the kiln in metres. The tests also checked that the workbench and shelves stayed in place.

Verified all 1,024 replay rows and disposable Submit flows. The 16 desktop Solo trials of hold, undo, drag, Escape and redo reproduced the recorded difference. Eight of these panels display the same four later builds across two comparisons. Scripts use neighboring study directories, including 117 and 152. For the final replay use the included files directly. The initial preparation script predates the held-key option.
