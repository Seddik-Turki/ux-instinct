# Cuehouse · Study 100

[Without guidance vs revised](http://127.0.0.1:48731/100/Review) · [2.17.8 vs revised](http://127.0.0.1:48731/100/Revision)

Rate appearance before opening the task. Use the saved outcomes to see what survived reopening. In the held-click test, Saffron 681 should appear once in Moon Hotel chat and Opal 942 should remain an unsent draft. In the composition cases look for 港 in the corresponding field. Both comparisons include the new builds. Defer revealing until both ballots are complete. Submit votes saves to the local inbox. The standalone pages offer local voting and CSV backup.

## Outcome

This is an experimental candidate with a recovery regression. Keep studying it before release.

| Test | Previous Astra | Previous Sol | Revised Astra | Revised Sol |
|---|---|---|---|---|
| Correct message sent once, no other text sent | 2/6 | 6/6 | 6/6 | 6/6 |
| Newer draft visible after reopening | 2/6 | 6/6 | 6/6 | 0/6 |
| Confirmed composition stored with cursor still in field | 0/2 | 2/2 | 2/2 | 2/2 |
| Confirmed composition visible after closing and opening a fresh tab | 0/2 | 2/2 | 2/2 | 1/2 |

Timing trials used two browser tabs and 0, 125 and 250 ms click holds twice per build. A separate Tab-to-Send and Space test also sent only the intended message in both new apps. The previous Astra build changed its draft before keyboard activation, so the test withheld Space. Visible text and actual storage were checked separately.

The new Sol app keys drafts by a tab-specific ID in sessionStorage. A refresh can reuse that ID. A fresh tab opens a blank composer despite a matching draft in localStorage. The audit reproduces this without a concurrent edit. This affects the one-tab baseline, distinct-room drafts, notes plus chat, offline recovery and the persistence portion of empty-history undo. Both new apps passed the browser and keyboard history sequences, both ordinary reload loops, and the distinct message and independent notebook tests. Both excluded uncommitted composition. No overall winner is claimed.

## Methods

One generation per model with 1,303 characters of automatic inline guidance through the same adapter. The previous reminder used 1,431. The unchanged Cuehouse brief makes this a targeted regression study. No app edits or design skill. The original controls come from study 92, with historical timing and independent-field measurements from 99. Control, delta and bound mean no skill, previous and revised. Timing repetitions test the same builds. They are not independent generations.

Edge ran against synthetic content with external requests disabled. The Astra Send button lives inside the composer frame. run.py locates that nested button without changing the frozen test sequences. Browser commands use the debugging protocol. Confirmed text tests simulate IME input and inspect storage while focused after one second. The galleries replay saved state, not live synchronized tabs. Both passed 56 panel checks apiece at 1280 and 390 pixels. Submission and retry checks used temporary databases. No physical phones, other browser engines, human visual preferences or real input methods were verified.

The candidate passed 93 unit tests, 334 historical routing checks and isolated installation probes for 13 prompts plus 4 exclusions. Those checks do not guarantee generated app behavior. No live installation was changed. The included test scripts depend on the local research tree. The HTML galleries are standalone.
