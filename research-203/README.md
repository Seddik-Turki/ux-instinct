# Kiln · Product switching

[Review](http://127.0.0.1:48731/203/Review) · [Revision](http://127.0.0.1:48731/203/Revision)

Development retest of Kiln with frozen 2.17.43 and the same synthetic user brief and tasks as study 200. Generate two assisted builds per model from scratch, with no quality retries. The routing change was informed by 200. Reuse both previous arms without regenerating them. Blind presentation is preserved, but outputs from study 200 are repeats and the corrected arm is generated later. Do not treat this as an independent blind holdout or pool design votes.

Require the original transfer, return and mixed workflows for both fields using keyboard shortcuts and native browser commands. Score offline handoff, switching, restart, sequential typing and layout separately.


| Scenario | Without | 2.17.43 | 2.17.42 |
|---|---:|---:|---:|
| Chat shortcuts | 1/4 | 4/4 | 0/4 |
| Description shortcuts | 1/4 | 4/4 | 0/4 |
| Chat browser commands | 1/4 | 4/4 | 0/4 |
| Description browser commands | 1/4 | 4/4 | 0/4 |
| Chat shortcuts after returning | 0/4 | 4/4 | 0/4 |
| Description shortcuts after returning | 0/4 | 4/4 | 0/4 |
| Chat browser commands after returning | 0/4 | 4/4 | 0/4 |
| Description browser commands after returning | 0/4 | 4/4 | 0/4 |
| All three editing workflows | 0/4 | 4/4 | 0/4 |
| Both histories work on return via both methods | 0/4 | 4/4 | 0/4 |
| Both fields retain final edits on return | 1/4 | 4/4 | 0/4 |
| Undo across fields via keyboard | 0/4 | 4/4 | 0/4 |
| Undo across fields via browser | 0/4 | 4/4 | 0/4 |
| All four routes twice | 1/4 | 4/4 | 0/4 |
| Drafts correct on reopen via both methods | 1/4 | 4/4 | 0/4 |
| Descriptions correct on reopen via both methods | 4/4 | 4/4 | 4/4 |
| Wrong product marker via browser Redo (lower is better) | 3/4 | 0/4 | 4/4 |
| Sequential keys through empty draft and reopen | 1/4 | 4/4 | 2/4 |
| Wrong product marker via sequential keys (lower is better) | 3/4 | 0/4 | 2/4 |
| Immediate typing after Send | 4/4 | 4/4 | 3/4 |
| New draft survives reconnect | 2/4 | 4/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 2/4 | 3/4 | 4/4 |
| Unfinished pair intact after switch (extra) | 4/4 | 4/4 | 2/4 |
| Unfinished pair present on reopen (extra) | 1/4 | 4/4 | 0/4 |
| Prompt interrupted extra test | 0/4 | 0/4 | 1/4 |
| One tab, save plus unsent chat on reopen (extra) | 2/4 | 4/4 | 4/4 |
| Two tabs, saved description survives both close orders (extra) | 4/4 | 4/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 | 4/4 |
| Entire offline cycle | 2/4 | 4/4 | 3/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 | 4/4 |

## Reading the result

[Review](http://127.0.0.1:48731/203/Review) compares unaided and corrected. [Revision](http://127.0.0.1:48731/203/Revision) compares the two assisted versions. Judge appearance before opening a recording. Use Submit to save locally.

The same 743-character chat-only route in study 200 became a 1,382-character combined editor cue after recognizing artwork as an asset in the shop. The harness ran hook-inline automatically on the unchanged prompt. It does not test discovery in a stock client. The four new builds passed transfer twice, return and mixed editing with both shortcuts and browser commands. Neither earlier group passed that combination. All four new builds retained the working text after reopening. They support direct editing, so this alone cannot demonstrate separation of unpublished drafts from saved descriptions.

The earlier eight builds are reused with their original observations. reuse.json lists the copied file hashes. This is one synthetic brief with two builds per model per arm. The fix was developed from this brief. Generation order, implementation variation and the small sample prevent general claims about model quality or design preference. Median output tokens were 16,439.5 unaided, 18,804 with 2.17.42 and 19,018 with 2.17.43.

## Remaining failure

The first corrected Astra app recorded zero copies after an offline send followed immediately by typing and switching. Its draft contained both consecutive messages. The other three builds passed. The simpler offline test passed on all four. In eight extra isolated trials of this Send button, the command arrived before the next input and all eight passed. In a diagnostic copy with dispatch delayed 400 ms, the next input arrived first in two trials and both reproduced the merged draft with no posted copy. Two trials typing after 600 ms instead passed. This supports an ordering explanation. The original failing run had no event-order trace. See [diagnostic](../research-204/README.md). No extra trials replaced original scores.

## Verification

All 4,256 replay rows matched. All 64 live chat sequences across two galleries, two workflows and two widths agreed with originals. Disposable ballots passed submit, update, persistence, error and retry. Send was reachable at its center in all 12 new active-state screens. No obvious text collisions appeared in the four 390 px previews. The galleries simulate storage. The scores use the original files in Edge. Printed ratings do not include human design judgments.
