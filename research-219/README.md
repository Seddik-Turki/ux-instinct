# Selvage · Project switching

[Review](http://127.0.0.1:48731/219/Review)

Selvage is an unseen brief for frozen 2.17.48. Two generations per arm and model. Reverse order across pairs. No additional design skill, UX hints in the user brief, substitutions for missed routes or quality retries. Rate appearance separately.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Dune and a different one in Sea Glass. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and design brief, twice via shortcuts and twice via browser commands. Independently return to each project and exercise its own Undo and Redo. Edit both fields and undo design brief before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.

Supplement. In a separate run, hold setTimeout callbacks scheduled by the local Send click until after typing the next sentence. Record focus, verbatim draft and transcript before and after release. Check online and offline in independent sessions. Distinguish apps that schedule no timer. This is a diagnostic and does not replace the real-time primary.


| Scenario | Without | 2.17.48 |
|---|---:|---:|
| Chat shortcuts | 1/4 | 4/4 |
| Design brief shortcuts | 1/4 | 4/4 |
| Chat browser commands | 1/4 | 4/4 |
| Design brief browser commands | 1/4 | 4/4 |
| Chat shortcuts after returning | 0/4 | 4/4 |
| Design brief shortcuts after returning | 0/4 | 4/4 |
| Chat browser commands after returning | 0/4 | 4/4 |
| Design brief browser commands after returning | 0/4 | 4/4 |
| Draft starts with N all three times | 4/4 | 3/4 |
| Next draft exact all three times | 4/4 | 3/4 |
| Offline send and recovery all three times | 4/4 | 3/4 |
| Next draft exact after 150 ms | 4/4 | 3/4 |
| Offline send and recovery after 150 ms | 4/4 | 3/4 |
| All three editing workflows | 0/4 | 4/4 |
| Both histories work on return via both methods | 0/4 | 4/4 |
| Both fields retain final edits on return | 1/4 | 4/4 |
| Undo across fields via keyboard | 0/4 | 4/4 |
| Undo across fields via browser | 0/4 | 4/4 |
| All four routes twice | 1/4 | 4/4 |
| Drafts correct on reopen via both methods | 1/4 | 4/4 |
| Design brief correct on reopen via both methods | 4/4 | 4/4 |
| Wrong project marker via browser Redo (lower is better) | 3/4 | 0/4 |
| Sequential keys through empty draft and reopen | 4/4 | 4/4 |
| Wrong project marker via sequential keys (lower is better) | 0/4 | 0/4 |
| Immediate typing after Send | 4/4 | 3/4 |
| New draft survives reconnect | 4/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 4/4 | 3/4 |
| Unfinished pair intact after switch (extra) | 0/4 | 4/4 |
| Unfinished pair present on reopen (extra) | 0/4 | 4/4 |
| Prompt interrupted extra test | 3/4 | 0/4 |
| One tab, save plus unsent chat on reopen (extra) | 4/4 | 4/4 |
| Two tabs, saved design brief survives both close orders (extra) | 4/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Undo after online Send via both methods (extra) | 0/4 | 4/4 |
| Sent text revived via browser (lower is better) | 4/4 | 0/4 |
| Timer probe offline (extra) | 4/4 | 3/4 |
| Timer actually held offline (coverage) | 0/4 | 0/4 |
| Timer probe online (extra) | 4/4 | 4/4 |
| Timer actually held online (coverage) | 0/4 | 0/4 |
| Entire offline cycle | 4/4 | 3/4 |
| No excess document width across 57 sizes | 3/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## Reading the results

[Build results](results.csv) · [Token usage](usage.csv) · [Local offline experiment](../research-223/README.md)

Each denominator counts four builds, two from Astra 6.3 and two from Sol 6.2. Repeating interactions checks reliability within each build. Small samples and a single synthetic brief limit generalization. No visual preference score is inferred.

Automatic activation supplied the 1,450-character guidance from the local route inline for all four assisted builds. This measures delivery through a hook. It does not measure spontaneous discovery. Median uncached input was 7,524.5 tokens without and 10,968.5 with guidance. Median output was 17,002.5 and 20,561.5 tokens respectively. Assisted builds logged five failed commands in total, controls zero. Tool use and cache hits vary.

The primary offline test favored controls. One assisted build still showed the queued message in the composer while awaiting delivery, even after 150 ms. No setTimeout callback was held during either supplemental probe in this round. A separate local experiment tests clearing after successful enqueue. Its results are excluded here.

The strongest gains involved returning to a project, keeping histories separate and recovering unsent work after closing two tabs. Three controls used modal editors which prevented simultaneous editing and blocked the unfinished switch. Those three count as unavailable in the all-build totals. Of the builds supporting concurrent editing, 0/1 controls and 4/4 assisted passed mixed Undo. A modal can be a legitimate design choice.

## Verification

Tests run in isolated Edge contexts against original generated pages. The first assisted Astra navigation exceeded the initial harness timeout. The initial records remain locally with .initial suffixes. Only the initial navigation allowance changed from 3.5 to 16 seconds. Original applications were retained.

The review uses simulated per-panel storage and bridges nested editors. Native focus, history and reopening can differ. Use the recordings for original behavior. The width sweep found excess document width in one control at 320 and 336 pixels. DOM warnings cannot rule out visual collisions in every state.

All 2,688 replay steps and 32 live keyboard comparisons at 390 and 1280 pixels matched the original observations. Submission, updates, persistence and retry passed on a disposable server.
