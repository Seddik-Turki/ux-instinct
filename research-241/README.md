# When a neighboring save breaks Redo

[Try four pairs](http://127.0.0.1:48731/241/Review) · [Per-run results](results.csv)

Type Signal 419 in chat. Undo it, change the floral brief, save where available, then return to chat and redo. Check whether the phrase returns once and the floral change survives. The replay also offers an ordinary Undo and a save with no changes.

| Correct chat history sequence | Without | With |
|---|---:|---:|
| Chat alone | 4/4 | 4/4 |
| Visit the editor without changing the brief | 2/4 | 4/4 |
| Change the brief, then undo and redo the draft | 0/4 | 4/4 |
| Undo the draft first and redo after changing the brief | 0/4 | 4/4 |

All four controls saved the changed brief and kept the message out of the transcript. One control cleared the draft even on an unchanged save and doubled it on Redo. Another retained the visible text while losing Undo. A visible draft alone is insufficient evidence for correct history. The plain chat trial already lost drafts on reopen in three controls, so restart loss alone cannot be attributed to sibling saves.

32 separate desktop browser contexts reused the eight Floret apps generated for study 234 with Astra 6.3 and Sol 6.2. The assisted arm used 2.17.51. This follow-up tests behavior in existing apps and cannot establish the effect of a later skill revision. The same builds occur in all rows. There is one trial per workflow and build. For an autosaving editor, the unchanged condition opens or focuses the editor without requiring an explicit Save action. Refocusing chat uses the browser focus method and the keyboard sends Ctrl+Z or Ctrl+Shift+Z. Only the final text is expected to survive reopening.

Run trial.py, observed.py, generate.py and compare.py. With the local review hub running, check_sequence.py verified 448 rows and keyboard navigation at two widths. live.py reproduced the pending Redo sequence through the final keystroke on all 16 panels at 390 and 1280 pixels. The original runs also closed and reopened the app. ballot_test.py verified Submit, updates, persistence, failure and retry against a separate temporary server.
