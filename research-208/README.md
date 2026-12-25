# UX Instinct 2.17.45 candidate

[Package](UX-Instinct-v2.17.45-candidate.zip) · [Held-key evidence](../research-207/README.md) · [Interactive examples](http://127.0.0.1:48731/207/Review)

Object movement now ignores a repeated arrow unless there is still an active move for that key and object. A repeat must never start a move. The continuity reference describes list selection, dragging and the fresh-press check. No controls, visual styling or shortcuts are added by this change.

The old viewer test exposed one assisted build that handled repeats after a drag correctly but let a repeat move a newly clicked list item. The diagnostic passed two runs with a guard before starting a group. The comparison still uses the original apps. This version has no generation scores yet.

Run build.py next to study 205. It verifies the input hash, changes the two copies of the movement rule, updates two exact guidance snapshots for that sentence, adds an activation test and extends the reference. Check with python -m unittest discover -s release, python coverage.py, python cases.py 208, python connect.py 208 and python integration.py UX-Instinct-v2.17.45-candidate.zip.

143 unit tests and 334 archived routing checks passed. Offline intent passed 28/28. Translation intent passed 53/54 with the existing translation notes ambiguity. The temporary integration project passed 13 positive cases and four exclusions. The workshop cue grew from 1,290 to 1,384 characters. Theatre, museum and shop guidance stayed at 1,398 characters. No active installation was changed.
