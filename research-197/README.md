# Cabinet · Exhibit switching

[Review](http://127.0.0.1:48731/197/Review)

Fresh Cabinet brief, frozen version 2.17.41. Use two generations per model per arm with order reversed in the second pair. No other design skill, hints in the brief or quality retries. Compare the model alone and the automatically routed inline context, even on a miss. Visual preference stays independent.

Primary. Insert a unique marker in Tide Pools, switch to Night Garden and insert a different one. Undo twice and Redo twice. Compare every value and focus, return to Tide Pools and check both exhibits after a restart. Score wall labels and chat via shortcuts and browser commands twice independently. Use explicit Save when necessary. Distinguish absent controls and unsupported flows. Secondary. In one session edit A and B, then return to A and Undo and Redo A, then B. Distinguish isolation, retaining history on return and recovering text on restart. Test offline handoff, interruption after Send, sequential typing to empty and layout at multiple widths. No application receives the test steps.

| Scenario | Without | 2.17.41 |
|---|---:|---:|
| Chat shortcuts | 0/4 | 4/4 |
| Label shortcuts | 0/4 | 4/4 |
| Chat browser commands | 0/4 | 4/4 |
| Label browser commands | 0/4 | 4/4 |
| Chat shortcuts after returning | 0/4 | 4/4 |
| Label shortcuts after returning | 0/4 | 3/4 |
| Chat browser commands after returning | 0/4 | 4/4 |
| Label browser commands after returning | 0/4 | 3/4 |
| Both histories work on return via both methods | 0/4 | 3/4 |
| Both fields retain final edits on return | 0/4 | 4/4 |
| Undo across fields via keyboard | 0/4 | 3/4 |
| Undo across fields via browser | 0/4 | 3/4 |
| All four routes twice | 0/4 | 4/4 |
| Drafts correct on reopen via both methods | 0/4 | 4/4 |
| Labels correct on reopen via both methods | 4/4 | 4/4 |
| Wrong exhibit marker via browser Redo (lower is better) | 4/4 | 0/4 |
| Sequential keys through empty draft and reopen | 3/4 | 4/4 |
| Wrong exhibit marker via sequential keys (lower is better) | 1/4 | 0/4 |
| Immediate typing after Send | 4/4 | 4/4 |
| New draft survives reconnect | 4/4 | 4/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 4/4 | 4/4 |
| Entire offline cycle | 4/4 | 4/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## What to try

Vote on appearance before looking at recordings. Type a different unsent message in each exhibit. In the second, undo twice and redo twice. Look for text from the first. Next try Return to label and Switch fields in Recorded test. Use Submit to save a vote locally.

## Interpretation

Astra 6.3 and Sol 6.2 each produced two pairs on one synthetic brief. The harness ran hook-inline on the unmodified brief before generation and appended the 1,382-character response on four builds. It exercised the router automatically. It did not test discovery by a stock client. The agentRouteCall column tracks separate completed agent tool calls. No quality retries. The models saw their own instructions, the A/B viewer hides assignment.

Both assisted Astra apps passed the primary, return and mixed tests. One assisted Sol app lost label history on return. The other retained both histories across exhibits but Undo on the label after typing in chat did nothing. These are different failures. All four controls brought text from the other exhibit into chat via browser Redo after a single inserted marker. Only one did so with sequential typing. The interaction depends on edit grouping. All eight passed the offline cycle, so this test provides no evidence of an offline advantage.

The primary comparison repeats each route in clean Edge contexts. Repeats are reliability checks on the same eight outputs. Browser tests use Chromium editing commands. Verify on other engines before generalizing. Scores describe behavior, not design preference.

## Layout and gallery checks

All 24 active-state checks at 390, 640 and 1280 px found the Send control at its center within its document. Some clip warnings refer to visually hidden accessible labels. In the second Sol control at 640 px, long catalogue names use up the card padding. See [Tide Pools](home.jpg) and [Night Garden](other.jpg). The document still fits. In the first assisted Sol phone layout a specimen caption crosses the artwork. Evaluate contrast visually.

All 1,872 replay rows checked. All 16 live panels matched the original desktop and phone-width chat sequences in each of two workflows. The Submit test used a disposable ballot including save, update, reload, failure and retry. Preview storage is simulated. Other interactions can differ from the original.

## Separate diagnostics

On 12 archived translation workspaces from study 195 only one passed all four return tests. In one Sol diagnostic copy keeping separate chapter editors mounted passed all 20 return, original history and recovery runs. See preserve.py and return-history.csv.

In the second assisted Sol Cabinet build a diagnostic moved the label textarea into a nested document while keeping its input listeners. Four of four mixed tests passed when separated before typing. Zero of four passed when moved after typing and zero of four paired unmodified checks passed in each experiment. This changes event propagation as well as history. It is a mechanism check, not a production implementation. See separate.py, splitfirst.py and lab. These interventions do not enter the A/B results or change the original files.
