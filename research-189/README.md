# Marquee · Recovering alternate edits

[Previous vs revised](http://127.0.0.1:48731/189/Revision) · [Without vs 2.17.39](http://127.0.0.1:48731/189/Review)

Development retest of 2.17.39 on the unchanged 186 prompt. Four fresh builds, two per model. Pair by model and run against the original four unassisted and four 2.17.38 builds. Supply the automatic inline hook output with no other design skill or quality retries. Preserve the original analyses and add checks for immediately typing after Send, explicit retyping offline and the width sweep. Retain the original samples. Test recovery buttons as well as selectors. A repeat of a development prompt with historical comparisons cannot establish generalization.

Primary. Open the first screening twice. While composing Japanese text in the first tab, replace the chat draft in the second. On cancellation recover the newer message. On confirmation offer both edits through the interface after closing tab two then tab one and reopening. Verify no sends or sampled unfinished text in storage. Run twice in fresh contexts. Require both successes. Record any alternate interaction beyond standard selects separately. Secondary. Check independent history, keyboard reorder, offline delivery, responsive fit and visual preference. No model receives the test procedures.

| Test | Without | 2.17.38 | 2.17.39 |
|---|---:|---:|---:|
| Cancel restores newer draft twice | 0/4 | 4/4 | 4/4 |
| Visible recovery button twice | 0/4 | 1/4 | 1/4 |
| Both fragments stored twice | 0/4 | 2/4 | 4/4 |
| Selected alternate via dropdown in repeat | 0/4 | 0/4 | 3/4 |
| Recovered both drafts via UI and passed cancellation twice | 0/4 | 1/4 | 4/4 |
| Clear, retype and send the same message offline | 4/4 | 4/4 | 4/4 |
| Typing after Send | 4/4 | 1/4 | 4/4 |
| Typing after offline Send | 4/4 | 1/4 | 4/4 |
| Replace with identical text, close offline and reconnect | 3/4 | 1/4 | 4/4 |
| Essay history and draft recovery | 3/4 | 4/4 | 4/4 |
| Two tabs editing different fields | 1/4 | 4/4 | 4/4 |
| Immediate next draft while offline | 4/4 | 1/4 | 4/4 |
| Offline Send, type, close, reconnect and reopen | 3/4 | 1/4 | 4/4 |
| Keyboard reorder and focus after move | 4/4 | 4/4 | 4/4 |
| Interleaved undo via keys | 0/4 | 4/4 | 4/4 |
| Interleaved undo via browser | 0/4 | 1/4 | 4/4 |
| No text-box warnings or overflow | 3/4 | 2/4 | 4/4 |
| No flagged HTML letter collisions or overflow at four widths | 4/4 | 4/4 | 4/4 |
| No horizontal overflow across sampled widths | 2/4 | 3/4 | 4/4 |

## Reading the comparison

Rate the design before trying the task. Use Solo for panel width. Submit stores votes locally. Recorded test includes keyboard and browser Undo, offline typing with a restart, confirming or cancelling concurrent drafts and intentional repeated sends. Live panels are isolated. Recovery across tabs uses recordings of original HTML in separate Edge contexts. One older app and one revised app access frames directly. Their previews use shadow roots because the sandbox isolates frames. Browser Undo can differ from the originals. The revised preview initially lost edits after reopening. Both widths passed the draft and essay check after the preview adjustment.

## Results and scope

All four revised builds let us recover the other draft after closing both tabs. Three used dropdowns and one used a button labelled Use this version. We extended the reader to activate the visible alternative on the button and repeated the measurement on the unchanged app. The first observation remains. The combined score requires two successful confirmation and cancellation runs, no observed send or sampled preedit, and both drafts stored and recoverable. CDP simulates IME input with trusted composing input and an untrusted composition end. Device behavior can differ.

The offline follow-up types Need 2 reels directly after clicking Send with no deliberate delay. After reading the field and transcript we close the tab, reopen, reconnect if needed and reopen once more. The first message must appear once. The new draft must persist without appearing in the transcript. We ran this test on the historical controls and the new builds. For three earlier apps a separate test that replaced a queued draft with identical text left Send disabled. Clearing and explicitly retyping worked. One earlier modal essay editor cannot switch fields with the editor open. It is marked unavailable in the replay and incomplete in the combined task.

## Layout and poster lettering

The HTML check uses text boxes and, for warnings, a separate painted-letter comparison at four widths. A 57-width resize sweep checks page overflow. One older skill build overflowed in the 607 px split panel. Use Solo to inspect it at full width.

SVG text requires a separate check. We inspected the four new 390 px opening screenshots. The second Astra poster has visibly crowded NIGHT and BUS lettering. A separate SVG probe found 155 shared pixels in the mobile image and 115 on desktop. The first Astra build had two shared pixels at phone width and 17 on desktop. The probe alternates black and white fills on disposable pages, subtracts repeated-frame differences and counts overlapping pixels above a threshold. It only covers matching SVG words in the visible scene. Tiny contacts can be intentional. These findings do not establish visual preference.

## Limits

This is a development retest of the same four pairings, two builds per model. The revised inline hook was 1,445 characters compared with 1,072. Median generated output was 24,646 tokens compared with 23,187 for the previous candidate and 17,677 unaided. The revised apps all passed the 57-width sweep. Across both pages, 992 replay rows matched, 32 live panels accepted typing and disposable ballot tests passed, including persistence and retry. Three new runs included failed commands but still returned complete apps. The comparison tests the supplied inline guidance. It cannot prove automatic discovery outside this installation or isolate changes from model variability. Keep the adjacent research folders for reproduction. The archive contains the original HTML and test artifacts without user ballots.
