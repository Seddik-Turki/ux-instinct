# Kiln · Product switching

[Review](http://127.0.0.1:48731/200/Review)

Fresh Kiln brief with frozen candidate 2.17.42. Two generations per arm per model. Reverse generation order across pairs. No design skill, UX instructions in the user brief or retries for poor quality. Log automatic routing misses and keep them in the assigned arm. Assess visual preference separately.

Primary outcome per app requires all three workflows. In Dune enter one marker, in Moss another. Undo twice then redo twice. Verify exact text and focus and check both after reopening. Repeat twice with shortcuts and native browser commands separately for description and chat. In a separate session edit both products, return to Dune and undo and redo there, then in Moss. In a fresh session edit the description then chat and undo the description first, then chat, then redo both. Verify focus and values throughout. Check offline handoff, switching and restart, sequential typing and active layouts separately. Use explicit Save if needed. Distinguish inaccessible controls, missing flows and measurement problems. Preserve generated files.


| Scenario | Without | 2.17.42 |
|---|---:|---:|
| Chat shortcuts | 1/4 | 0/4 |
| Description shortcuts | 1/4 | 0/4 |
| Chat browser commands | 1/4 | 0/4 |
| Description browser commands | 1/4 | 0/4 |
| Chat shortcuts after returning | 0/4 | 0/4 |
| Description shortcuts after returning | 0/4 | 0/4 |
| Chat browser commands after returning | 0/4 | 0/4 |
| Description browser commands after returning | 0/4 | 0/4 |
| All three editing workflows | 0/4 | 0/4 |
| Both histories work on return via both methods | 0/4 | 0/4 |
| Both fields retain final edits on return | 1/4 | 0/4 |
| Undo across fields via keyboard | 0/4 | 0/4 |
| Undo across fields via browser | 0/4 | 0/4 |
| All four routes twice | 1/4 | 0/4 |
| Drafts correct on reopen via both methods | 1/4 | 0/4 |
| Descriptions correct on reopen via both methods | 4/4 | 4/4 |
| Wrong product marker via browser Redo (lower is better) | 3/4 | 4/4 |
| Sequential keys through empty draft and reopen | 1/4 | 2/4 |
| Wrong product marker via sequential keys (lower is better) | 3/4 | 2/4 |
| Immediate typing after Send | 4/4 | 3/4 |
| New draft survives reconnect | 2/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 2/4 | 4/4 |
| Unfinished pair intact after switch (extra) | 4/4 | 2/4 |
| Unfinished pair present on reopen (extra) | 1/4 | 0/4 |
| Prompt interrupted extra test | 0/4 | 1/4 |
| One tab, save plus unsent chat on reopen (extra) | 2/4 | 4/4 |
| Two tabs, saved description survives both close orders (extra) | 4/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Entire offline cycle | 2/4 | 3/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## Interpretation

[Open the comparison](http://127.0.0.1:48731/200/Review) and rate appearance before using Recorded test. Try Leave without saving, Two tabs and Offline Send. Use Submit to save locally.

One synthetic prompt. Two Astra 6.3 and two Sol 6.2 pairs. All four assisted runs received the same 743 characters through hook-inline. The harness applied routing before generation, so this measures prompt routing rather than skill discovery by a stock client. The word illustration suppressed combined editor guidance. The misses remain in these results. No assisted output passed all four transfer routes. One unaided output did. Nobody passed the combined endpoint. Candidate 2.17.43 was developed from this routing miss and is evaluated separately.

## Additional observations

The unfinished test writes chat then description and leaves without pressing Save. Both original drafts were recovered on reopen by one unaided Astra app. It kept a separate saved value and offered Resume unsaved draft. One assisted Sol app explicitly required Save or Cancel before changing products. Its first trace looked like a leak. A visible status notice and the current product confirmed navigation was blocked. The corrected trace records a prompt. Interpret recovery separately from explicit saving.

All four assisted apps preserved the saved description and unsent chat in both tab closing orders. None of the controls did. Two controls also failed in a single tab. For the two controls that did work in one tab, trace.py found the chat marker in storage after returning to the editor. Saving the description removed the chat marker before closing either tab. See writes.json. One initial navigation timeout in the second Sol control occurred before testing and was repeated in isolation.

On one assisted Astra run, typing immediately after Send lost the first letter. Four additional immediate attempts lost it once. Four attempts with a 120 ms delay kept it. The missed key reached the page before focus returned to the composer. See sendtiming.json. This diagnostic did not change the score.

All 2,128 replay rows and 32 live panel sequences matched. Disposable Submit, update, persistence, failure and retry passed. Original outputs were tested in Edge. The preview simulates storage and should be judged separately. The page width sweep does not rule out local clipping. The additional active-state screen found message label warnings on visually hidden labels. Visual preference remains open.
