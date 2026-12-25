# Playbill Lane · Show switching

[Review](http://127.0.0.1:48731/206/Review)

Playbill Lane is an unseen brief for frozen 2.17.44. Two generations per arm and model. Reverse order across pairs. No additional design skill, UX hints in the user brief, substitutions for missed routes or quality retries. Rate appearance separately.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Lanterns and a different one in Paper Moon. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and synopsis, twice via shortcuts and twice via browser commands. Independently return to each show and exercise its own Undo and Redo. Edit both fields and undo synopsis before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.


| Scenario | Without | 2.17.44 |
|---|---:|---:|
| Chat shortcuts | 0/4 | 4/4 |
| Synopsis shortcuts | 1/4 | 4/4 |
| Chat browser commands | 0/4 | 4/4 |
| Synopsis browser commands | 1/4 | 4/4 |
| Chat shortcuts after returning | 0/4 | 4/4 |
| Synopsis shortcuts after returning | 0/4 | 4/4 |
| Chat browser commands after returning | 0/4 | 4/4 |
| Synopsis browser commands after returning | 0/4 | 4/4 |
| Draft starts with N all three times | 4/4 | 3/4 |
| Next draft exact all three times | 4/4 | 3/4 |
| Offline send and recovery all three times | 2/4 | 3/4 |
| Next draft exact after 150 ms | 4/4 | 3/4 |
| Offline send and recovery after 150 ms | 2/4 | 3/4 |
| All three editing workflows | 0/4 | 4/4 |
| Both histories work on return via both methods | 0/4 | 4/4 |
| Both fields retain final edits on return | 0/4 | 4/4 |
| Undo across fields via keyboard | 0/4 | 4/4 |
| Undo across fields via browser | 0/4 | 4/4 |
| All four routes twice | 0/4 | 4/4 |
| Drafts correct on reopen via both methods | 0/4 | 4/4 |
| Synopses correct on reopen via both methods | 4/4 | 4/4 |
| Wrong show marker via browser Redo (lower is better) | 4/4 | 0/4 |
| Sequential keys through empty draft and reopen | 2/4 | 4/4 |
| Wrong show marker via sequential keys (lower is better) | 1/4 | 0/4 |
| Immediate typing after Send | 4/4 | 3/4 |
| New draft survives reconnect | 2/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 2/4 | 3/4 |
| Unfinished pair intact after switch (extra) | 3/4 | 4/4 |
| Unfinished pair present on reopen (extra) | 2/4 | 4/4 |
| Prompt interrupted extra test | 0/4 | 0/4 |
| One tab, save plus unsent chat on reopen (extra) | 2/4 | 4/4 |
| Two tabs, saved synopsis survives both close orders (extra) | 4/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Undo after online Send via both methods (extra) | 0/4 | 3/4 |
| Sent text revived via browser (lower is better) | 4/4 | 1/4 |
| Entire offline cycle | 2/4 | 3/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## Interpretation

Four paired comparisons across Astra 6.3 and Sol 6.2. All eight generations were usable. The assisted arm used automatic local hook routing into the hosted synthetic task, with 1,398 characters of guidance. This measures that integration. It does not test whether a model discovers the skill unaided. No designs were ranked automatically.

The primary recovery sequence passed all three attempts in three assisted builds and two unaided builds. Immediate typing alone went the other way. In one assisted Astra build the original message was already in the supposedly fresh draft. The result was Signal 419Next paragraph. The N was present in the wrong position. An extra 150 ms did not help. See the [separate blur experiment](../research-210/README.md). The other four unaided failures in the online history probe involved sent text coming back through Redo. Transcript counts alone miss both defects.

Editing histories and reopening two tabs showed the clearest differences in this small sample. Repetitions are reliability probes of each build. The 57 viewport widths and four DOM checks do not cover every state, SVG label, or visual preference.

## Verification

The initial return checks tried to save unchanged text in two unaided Astra apps. Their Save controls were disabled. The corrected checks skipped disabled saves in those builds and kept the initial observations. One tab navigation timeout on the second assisted Sol build was archived and rerun. No generated HTML was edited for scoring.

Recordings use original runs. The sandbox uses ephemeral storage for nested editors. One preview routes show links directly to the existing show handler because fragment navigation failed inside the preview. Both original gallery check files were retained as .initial. All 2,560 replay rows and 32 live panel checks at 390 and 1280 pixels passed after the preview adjustment. A disposable ballot verified submission, editing, persistence and retry.
