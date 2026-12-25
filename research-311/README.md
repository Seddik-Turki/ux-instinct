# Two messages after a conflict

[Try the blind comparison](http://127.0.0.1:48731/311/Review) · [Failure analysis](../research-308/README.md)

A manual repair to one study 303 Astra app. Both versions start from the same saved state. In Juniper, choose Hazel 527, send it and type Cotton 891 without clicking. Undo and redo that typing. Send again and reopen. Look for the unused Birch 416 draft.

The original sent Birch 416 Cotton 891 as the second message. The repaired version sent Cotton 891, retained Birch separately and left the composer empty on reopening. The change exposes an empty continuation after a sent revision instead of putting the remaining unsent revision directly into the composer. This is a focused example for the local ledger. Concurrent sends from other tabs and tied timestamps remain untested.

Run repair.py, compare.py, verify.py --native, verify.py --prep and verify.py. The reproduction passed at 390 and 1280 px for both original files and the served comparison. The single-pair ballot test covers partial submission, edits, retry and restart in a disposable inbox. No real votes submitted. This repair is separate from model results.
