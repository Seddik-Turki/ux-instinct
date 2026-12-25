# Halftone · What should Redo restore after Send?

[Plain vs 2.18.30](http://127.0.0.1:48731/497/Review) · [2.18.29 vs 2.18.30](http://127.0.0.1:48731/497/Revision) · [Sending in the other tab](http://127.0.0.1:48731/501/Review)

Rate design before using the replay. Full screen preserves edits, New tab starts a separate copy and Submit stores votes on this computer. Each gallery has four pairs. Some builds recur across galleries, so later impressions may be influenced by earlier views.

## Finding

The newer cue fixed an otherwise consistent failure under the single-insertion test. All four 2.18.30 builds restored the entire second draft. Every other build brought back two copies of the already-sent text in the composer and saved the result. The conversation still contained just one sent message. All twelve handled individual keys without reviving the old text. A single Redo may restore a prefix because editors group keystrokes differently.

| Builds passing out of four | Plain | 2.18.29 | 2.18.30 |
|---|---:|---:|---:|
| New draft only after single insertion, Undo twice, Redo and reopen | 0 | 0 | 4 |
| Undo and Redo within the new draft when typing individual keys | 4 | 4 | 4 |
| Whole draft back in one Redo after typing keys | 0 | 0 | 1 |
| New draft survives both remote send paths in study 501 | 0 | 0 | 4 |
| Send by click, Enter and Space | 4 | 4 | 4 |
| Long message at both 390 and 680 px | 4 | 4 | 4 |
| Unchanged message sent once after idle tab switch | 4 | 1 | 0 |
| Replaced draft held for fresh click | 0 | 4 | 4 |
| Same words retyped, held for fresh click | 0 | 4 | 4 |
| All three interrupted cases twice | 0 | 1 | 0 |
| Median output tokens | 16,530.5 | 16,663 | 18,325.5 |
| Added characters | 0 | 791 | 980 |

Both assisted conditions protected changed messages. The plain builds sent the replacement on all eight replacement trials and sent after retyping on all eight retype trials. Unchanged sends remain a concern. The test defines a valid click after return as intentional. A product can instead choose to cancel on focus loss. [Candidate 2.18.31](../research-503/README.md) addresses that distinction.

## Design findings

The detector separates same-node, same-baseline rectangles from intersections between different labels. rect_test.py checks both scenarios. Two updated builds had a floating Latest messages control covering conversation text. Phone screenshots confirmed both. There were four flags across 36 opening layouts. No visual preference was inferred. The [dedicated row](http://127.0.0.1:48731/502/Review) and [existing footer](http://127.0.0.1:48731/505/Review) demonstrations use copies of different apps. Neither fix changes these benchmark results.

## Scope and reproduction

Two independent builds each on Astra 6.3 and Sol 6.2 per condition. No extra design skill, voluntary lookup or rerolls. The host supplied the local inline hook output when applicable. The first draft and the second draft were entered with keyboard.insert_text or keyboard.type in desktop Edge. Single insertion does not test the OS clipboard. These are small samples of one synthetic brief, with no causal claim about design quality.

See protocol.md and freeze.json. inspect_builds.py checks frozen inputs. summary.py writes strict whole-text results in scores.csv. analyze.py writes the grouping-aware primary results in recovery.csv. history_audit.py retains exact field states in history.csv. evidence.py checks 72 interrupted trials in results.csv. layout_check.py and overlaps.py review geometry. steps.py and steps.py Revision exercise the browser pages. ballot_test.py uses a disposable database. verify.py checks source identity, all 664 replay frames per page and the validation records.

