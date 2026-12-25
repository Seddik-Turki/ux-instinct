# Two editors and a chat draft

[Try the eight pairs](http://127.0.0.1:48731/272/Review) · [Results](results.csv)

Sixteen archived Floret and Nightjar applications, two contexts each. In one condition the second tab already has the document open. In the other it opens after the first saves Pollen 864 at the start and drafts Signal 419. In the second tab append Cedar 852, undo and redo. Close the second editor, then the first, then reopen.

| Exact state after reopening | Early without | Early with | Late without | Late with |
|---|---:|---:|---:|---:|
| Both edits, original body and draft | 0/8 | 8/8 | 2/8 | 8/8 |
| First edit | 2/8 | 8/8 | 8/8 | 8/8 |
| Second edit | 6/8 | 8/8 | 6/8 | 8/8 |
| Chat draft | 2/8 | 8/8 | 4/8 | 8/8 |
| Undo and Redo before closing | 8/8 | 8/8 | 8/8 | 8/8 |

All early assisted second editors already displayed the first edit before typing, compared with zero controls. The two edits were sequential. This tests synchronization and stale saves. It does not establish simultaneous conflict resolution or whether a missing edit is recoverable elsewhere.

Run run.py 234 show and run.py 244 show. For the Nightjar first Astra control the draft probe switched panes and hid the editor. Both invalid setups remain archived. Run corrected.py 244 show1-astra-control to read the hidden chat field without switching panes. Then inspect_runs.py, compare.py, check_sequence.py, live.py 234, live.py 244 and ballot_test.py. Verified 384 replay rows, 32 live typing checks and Submit on a disposable database. The independent previews simulate storage. Replays use the two-tab tests in Edge.
