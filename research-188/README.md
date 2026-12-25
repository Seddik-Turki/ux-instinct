# Limelight · Interrupted keyboard and pointer history

[Without vs revised](http://127.0.0.1:48731/188/Review) · [Earlier vs revised](http://127.0.0.1:48731/188/Revision)

Fresh offline Edge probes on the twelve existing apps from 181. Five keydowns represent one held Right. Change focus to an embedded blank frame, verify a trusted blur, release the key, return and tap Right once. Undo the tap, undo the hold and replay both. In separate cases undo the hold first and cancel a new mouse drag by Escape or blur. Check the original position, redo the keyboard move and undo it again.

| Interaction | Without | 2.17.35 | 2.17.37 |
|---|---:|---:|---:|
| Focus loss during a held key, tap and undo twice then redo twice | 0/4 | 4/4 | 4/4 |
| Hold and undo to the original position | 0/4 | 4/4 | 4/4 |
| Undo, drag, Escape, redo then undo | 0/4 | 4/4 | 4/4 |
| Undo, drag, focus loss, redo then undo | 0/4 | 4/4 | 4/4 |

If the first Undo fails, the app fails the sequence before we can measure preservation of redo. Do not interpret this as a separate cancellation defect. Measurements use visible prop coordinates. The browser focus change does not simulate OS suspension. Controls are historical, two per model. Replays represent standalone measurements. Live panels simulate storage. The two widths covered 768 replay rows and 32 live panel checks. Use probe.py with each arm name, prepare.py, compare.py, then the QA scripts and report.py with the adjacent study folders present.
