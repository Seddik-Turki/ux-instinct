# Folio · 2.18.6 stability retest

[Compare no skill and 2.18.6](http://127.0.0.1:48731/412/Review) · [Compare 2.18.4 and 2.18.6](http://127.0.0.1:48731/412/Revision)

Try the two live apps and vote before reading the findings. Full screen preserves edits and New tab opens a clean instance. Use Replay tests to inspect measured behavior. Submit stores your vote locally.

## Findings

| Completed behavior out of four | Control | 2.18.4 | 2.18.5 | 2.18.6 |
|---|---:|---:|---:|---:|
| Message present once after reload | 4 | 4 | 2 | 4 |
| Undo in label after editing three fields, then Redo | 0 | 4 | 2 | 4 |
| Both drafts after switching and closing | 2 | 4 | 2 | 4 |
| Recover displaced prose through saved history | 4 | 4 | 2 | 4 |
| Restore Undo and Redo from either field with chat unchanged | 0 | 2 | 2 | 4 |
| Visible Undo restores both fields | 0 | 4 | 0 | 4 |
| Offline first send followed by a second message | 4 | 3 | 2 | 4 |
| Same with offline close and reopen | 2 | 3 | 2 | 4 |

The two broken Astra apps from 2.18.5 remain counted in the denominator. Their interrupted workflows were unscored and never replaced with diagnostic repairs. See 410 for original evidence. The earlier controls and 2.18.4 results come from 408 and 410. The only new generations are four builds with 2.18.6, two per model. GPT-6.3 Astra and GPT-6.2 Sol received the same synthetic brief. The automatic inline hook appended 1252 characters. No rerolls or extra design skill.

All four new builds retained one message and both text edits after first typing and reload. Mean reported input/output tokens were 18,473 and 18,750.25, compared with 18,211.5 and 14,071.75 without the skill. Roughly 33% more output. These are observed counts on a familiar case used for tuning. They cannot establish causation, generalization or visual preference.

## Methods

The runtime tests used local isolated Edge contexts with external requests blocked. Reconnect changed the browser connectivity flag. Message copies were counted in the local interface. Shared-editor controls use storage reads for hidden fields. The button test looks for Undo or Undo restore. Overlap checks at 320, 390, 720 and 1280 px found no flags in visible text ranges or tested controls. They exclude textarea internals and do not establish overall design quality.

See protocol.md, freeze.json, selectors.json and outcomes.csv. Run verify.py with offline Playwright and Pillow to audit recorded evidence. Browser harnesses include smoke.py, probe.py, restart.py, compose.py, reconnect.py, overlap.py and survey.py. Earlier observations are reused for comparison. The candidate archive and package tests are in 411.

For each gallery, 57 replay entries per app passed at 390 and 1280 px across all eight sides. That is 912 image, caption and fit checks per gallery. All eight fullscreen cycles and new-tab Send checks passed per gallery. Disposable ballots passed partial submission, update, persistence, flags, failure and retry. No replay errors recorded.
