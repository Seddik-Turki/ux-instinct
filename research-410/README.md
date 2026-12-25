# Folio · targeted retest of 2.18.5

[Baseline vs revision](http://127.0.0.1:48731/410/Review) · [Previous vs revised skill](http://127.0.0.1:48731/410/Revision)

Keep 2.18.4 as the reference. The revision helped the two Sol samples, while both Astra samples had editor errors. Try Editing and Send in Replay. The two affected originals remain interactive. Unscored steps are marked. No repaired app enters the comparisons or the scores.

| Completed behavior | No skill | 2.18.4 | 2.18.5 |
|---|---:|---:|---:|
| One message retained after reload | 4/4 | 4/4 | 2/4 |
| Focused Undo with sibling text unchanged | 0/4 | 4/4 | 2/4 |
| Whole edition Undo and Redo from either field with chat unchanged | 0/4 | 2/4 | 2/4 |
| Offline first send then another message after reconnect | 4/4 | 3/4 | 2/4 |
| Same sequence with offline tab closure and reopening | 2/4 | 3/4 | 2/4 |
| Matching visible Undo brings back both texts | 0/4 | 4/4 | 0/4 |

The denominator includes all generated builds. Two revised Astra outputs failed prerequisite editing, so most downstream steps are unscored for them. See outcomes.csv. Both previous Sol builds reversed only the focused field. Both revised Sol builds restored both bodies via Ctrl+Z and Ctrl+Shift+Z from either field and kept each chat message separate. Neither offered a matching visible Undo after restoration. The button check only recognizes Undo or Undo restore.

## Design and limitations

Known brief from 408. Four fresh assisted builds, two each on GPT-6.3 Astra and GPT-6.2 Sol, no tool use, retries or style add-on. Original controls and earlier assisted comparisons reused. All four new generations received the frozen 1420-character cue via automatic inline activation. Average input/output tokens were 18,504.5 and 18,905. The previous assisted averages were 18,472.5 and 19,240.25. Small samples do not establish causality or visual preference.

Native Edge tests use isolated local contexts with requests blocked. The network tests change browser connectivity signals and count local message copies. Both-fields and restart trials were run on earlier builds too. The restart and visual checks were exploratory. Overlap checks inspect visible text ranges and control overflow, excluding text inside textareas. The first revised Astra app threw errors during sizing. Empty content cannot count as good layout. Use the screenshots for visual judgment.

## Diagnosis

The first Astra build reused label and essay as both SVG symbol and textarea IDs. On startup selection targeted an SVG symbol. A sent message appeared but disappeared on reload. The second build compared a missing optional transaction with an absent last history entry, then read a property from a null group. First typing failed and Send stayed disabled. See diagnose.py and diagnose2.py. Separate copies changed just icon references or the null guard. Each kept one message after reload and passed focused editing and edition Undo/Redo from either field. These limited checks only isolate the observed defects.

## Verification

Use Python UTF-8 with offline Playwright and Edge. Run summary.py to verify recorded evidence. Key sources are probe.py, earlier.py, compose.py, restart.py, both_fields.py, queue_summary.py, overlap.py and smoke.py. Original arms are in 408. Reproduction uses the existing frozen apps. The launch script is reserved for a fresh generation in a separate clean study.

Per gallery, the review checks covered 360 captured steps and 96 marked unavailable steps at each of two widths. All eight fullscreen transitions and independent tabs passed per gallery. Seven of eight independent tabs displayed the new message immediately, with the original first-editor persistence failure still observable after reload in native tests. The known app exceptions are logged separately. Both disposable ballots passed partial save, update, persistence, failure and retry. The shared hub stylesheet now hides unavailable replay images.
