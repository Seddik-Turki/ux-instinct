# Foley · Project switching

[Review](http://127.0.0.1:48731/232/Review)

Follow-up to 226. Same prompt. Freeze 2.17.51 and run just the assisted arm twice per model. Compare the four prior 2.17.50 assisted builds against four fresh matched builds. This prompt informed the routing fix. No claim of unseen generalization. No replacement of failed generations. Primary editing outcome is Undo and Redo after returning to each project, independently for both editors. Require all three offline typing trials for the send check.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Night Ferry and a different one in Footfall. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and design brief, twice via shortcuts and twice via browser commands. Independently return to each project and exercise its own Undo and Redo. Edit both fields and undo design brief before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.

Supplement. In a separate run, hold setTimeout callbacks scheduled by the local Send click until after typing the next sentence. Record focus, verbatim draft and transcript before and after release. Check online and offline in independent sessions. Distinguish apps that schedule no timer. This is a diagnostic and does not replace the real-time primary.

Replicate the primary offline test on the new brief. Also try submitting identical text twice on purpose and reconnect twice. Keep local queue acceptance separate from delivery.


| Scenario | 2.17.50 | 2.17.51 |
|---|---:|---:|
| Starts without a script error | 4/4 | 3/4 |
| Chat shortcuts | 0/4 | 3/4 |
| Sound brief shortcuts | 3/4 | 3/4 |
| Chat browser commands | 0/4 | 3/4 |
| Sound brief browser commands | 3/4 | 3/4 |
| Chat shortcuts after returning | 0/4 | 3/4 |
| Sound brief shortcuts after returning | 0/4 | 3/4 |
| Chat browser commands after returning | 0/4 | 3/4 |
| Sound brief browser commands after returning | 0/4 | 3/4 |
| Draft starts with N all three times | 4/4 | 3/4 |
| Next draft exact all three times | 4/4 | 3/4 |
| Offline send and recovery all three times | 4/4 | 3/4 |
| Next draft exact after 150 ms | 4/4 | 3/4 |
| Offline send and recovery after 150 ms | 4/4 | 3/4 |
| All three editing workflows | 0/4 | 3/4 |
| Both histories work on return via both methods | 0/4 | 3/4 |
| Both fields retain final edits on return | 0/4 | 3/4 |
| Undo across fields via keyboard | 0/4 | 3/4 |
| Undo across fields via browser | 0/4 | 3/4 |
| All four routes twice | 0/4 | 3/4 |
| Drafts correct on reopen via both methods | 0/4 | 3/4 |
| Sound brief correct on reopen via both methods | 4/4 | 3/4 |
| Wrong project marker via browser Redo (lower is better) | 4/4 | 0/4 |
| Sequential keys through empty draft and reopen | 2/4 | 3/4 |
| Wrong project marker via sequential keys (lower is better) | 2/4 | 0/4 |
| Immediate typing after Send | 4/4 | 3/4 |
| New draft survives reconnect | 4/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 3/4 |
| Offline edit, switch, restart, reconnect and recheck | 4/4 | 3/4 |
| Unfinished pair intact after switch (extra) | 2/4 | 3/4 |
| Unfinished pair present on reopen (extra) | 1/4 | 3/4 |
| Prompt interrupted extra test | 2/4 | 0/4 |
| One tab, save plus unsent chat on reopen (extra) | 4/4 | 3/4 |
| Two tabs, saved design brief survives both close orders (extra) | 4/4 | 3/4 |
| Two tabs, unsent chat survives both close orders (extra) | 4/4 | 3/4 |
| Two tabs, both close orders complete (extra) | 4/4 | 3/4 |
| Undo after online Send via both methods (extra) | 0/4 | 3/4 |
| Sent text revived via browser (lower is better) | 4/4 | 0/4 |
| Timer probe offline (extra) | 4/4 | 3/4 |
| Timer actually held offline (coverage) | 0/4 | 0/4 |
| Timer probe online (extra) | 4/4 | 3/4 |
| Timer actually held online (coverage) | 0/4 | 0/4 |
| Two deliberate sends, two reconnects and a private draft | 4/4 | 3/4 |
| Composer empty after each intended send | 4/4 | 3/4 |
| Entire offline cycle | 4/4 | 3/4 |
| No excess document width across 57 sizes | 4/4 | 3/4 |
| No DOM text warnings at four widths | 3/4 | 3/4 |

## Interpreting the follow-up

[Build data](results.csv) · [New token usage](usage.csv) · [Previous benchmark](../research-226/README.md) · [Startup diagnostic](http://127.0.0.1:48731/233/Review)

The four prior builds are the assisted 2.17.50 arm from 226. reference.py imports copies with a prior filename suffix and records the hashes in provenance.json. All prior metrics match the earlier CSV. The other four builds are fresh generations using the identical brief on Astra 6.3 and Sol 6.2 with automatic inline routing. This prompt informed the route change, so the results are diagnostic. The previous builds ran earlier. Model variation and caching remain possible explanations for differences.

The new cue addresses editing and offline chat together. Each runnable 2.17.51 app kept Undo and Redo separate after project changes and continued to pass all three immediate typing trials. One generated app failed on startup at both widths. The original in the comparison shows a nonfunctional shell. Missing tests are blank in the CSV and marked Startup error in the replay. Success totals use the full four attempts. Adverse events are observable only for apps that start. The syntax correction in 233 is excluded.

Guidance grew from 743 to 1,449 characters. Median uncached model input rose from 7,671.5 to 14,244.5 tokens, and median output from 20,127 to 24,175. There were ten failed tool commands across the four new builds. This is a meaningful cost and reliability concern. No design preference is inferred.

Two sets of empty editor frames were individually reviewed for the gallery wrapper. The native tests preserve the original files. In one app the offline label changed to show a queue count. The corrected harness checks the checkbox directly. The supplemental timer probe releases the timer in the window containing the Send button. The initial observations remain in .initial files. The probe did not hold a timer in these builds.

All 2,768 replay cells matched, including 346 placeholders for the original startup failure. All 32 panel observations agreed with the source pages, including four checks of the nonstarting panel. The disposable ballot server passed submission, persistence, edits and retry. Only the exact known script exception from the original failed frame was accepted.
