# Cuehouse · Study 95

[Without vs scoped](http://127.0.0.1:48731/95/Review) · [2.17.4 vs scoped](http://127.0.0.1:48731/95/Revision)

Both comparisons share the same two new builds. Finish both before revealing sides. Rate the design first and select Solo. Type in notes, type an unsent chat draft, click back in notes and press Ctrl+Z. Check the draft and cursor. Repeat in the opposite order. Choose Undo notes, Undo chat or Empty notes history for the saved outcomes of automated tests. The snapshots restore local storage only. Start fresh to create live undo history. Submit votes saves to the local review inbox. The standalone copies offer local ballots and CSV backup.

## Findings

| Passed | No skill | 2.17.3 | 2.17.4 | 2.17.5 |
|---|---|---|---|---|
| Keyboard undo notes then chat and redo both | 0/2 | 0/2 | 0/2 | 2/2 |
| Undo chat first after editing notes last, including focus | 0/2 | 0/2 | 0/2 | 2/2 |
| Undo on untouched notes leaves chat alone | 0/2 | 0/2 | 0/2 | 2/2 |
| Editing chat preserves pending notes redo | 0/2 | 0/2 | 0/2 | 2/2 |
| Restore replaced selection range | 2/2 | 2/2 | 2/2 | 2/2 |
| Undo a quickly typed word as a group | 1/2 | 1/2 | 1/2 | 2/2 |
| Independent Undo via Edge editing command | 0/2 | 0/2 | 0/2 | 0/2 |

In both new builds the keyboard changes persisted after reopening. Both kept unconfirmed composition out of local storage, undid a committed Japanese character as one step, retained newer typing and passed the offline queue and wrong-room checks. Neither sends a message with plain Enter. The brief asks for a Send button. No preference is assumed.

## Browser command caveat

commands.py issues Edge editing commands through the debugging protocol, separately from actual Ctrl+Z and Ctrl+Shift+Z. This does not click the OS menu. With the cursor in notes, the cancelable historyUndo event targeted the last edited chat field. Both new builds changed the wrong field. In a separate diagnostic, focus.py forwarded the operation to the active textarea. Both then undid notes correctly, but the browser sent no corresponding historyRedo event. Keyboard redo still worked. This diagnostic was excluded from all scored apps.

In a minimal offline comparison, placing the chat area in a separate frame allowed independent undo and redo through both paths in Edge. The two-textarea shared document failed both paths. See isolate.json. That technique needs accessibility, focus order, sizing, composition, theme and cross-browser testing before recommending it in a skill.

## Evidence and limits

One synthetic app, two models, one generation per condition per model. Studies 92 and 93 provide historical builds. The new builds use the frozen same-brief experiment with automatic hook-inline selection via an adapter. No external design skill. No human preference conclusion. No live skill installation. Browser checks at 1280 and 390 pixels verified live undo and replay values for both galleries. Submission, updates and retry tests used temporary databases. Underlying unit, coverage and isolated installation checks passed. The 334 historical checks overlap with other checks.

checks.csv uses control, candidate, mixed and scoped in table order. loaded counts successful detailed lookups. The inline text was verified separately against proposed.txt. Reopen columns verify persistence of the observed state, including failures. Leaks, wrongCast, draftPersisted and persisted indicate undesirable outcomes. The Sol control could not go offline and is excluded from delivery scoring. Scripts depend on sibling study folders. The included skill archive and both standalone galleries can be used separately.
