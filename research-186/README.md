# Marquee · Recovering alternate edits

[Without vs 2.17.38](http://127.0.0.1:48731/186/Review)

New synthetic application with the same workflow as study 185. Lock the brief and use the frozen 2.17.38 release before examining activation. Two runs each per arm for Astra 6.3 and Sol 6.2. Alternate order by model and run. No extra design skill or quality retries. Supply the hook output automatically inline even if empty.

Primary. Open the first screening twice. While composing Japanese text in the first tab, replace the chat draft in the second. On cancellation recover the newer message. On confirmation offer both edits through the interface after closing tab two then tab one and reopening. Verify no sends or sampled unfinished text in storage. Run twice in fresh contexts. Require both successes. Record any alternate interaction beyond standard selects separately. Secondary. Check independent history, keyboard reorder, offline delivery, responsive fit and visual preference. No model receives the test procedures.

| Test | Without | 2.17.38 |
|---|---:|---:|
| Cancel restores newer draft twice | 0/4 | 4/4 |
| Visible recovery button twice | 0/4 | 1/4 |
| Both fragments stored twice | 0/4 | 2/4 |
| Selected alternate via dropdown in repeat | 0/4 | 0/4 |
| Recovered both drafts via UI and passed cancellation twice | 0/4 | 1/4 |
| Clear, retype and send the same message offline | 4/4 | 4/4 |
| Typing after Send | 4/4 | 1/4 |
| Typing after offline Send | 4/4 | 1/4 |
| Replace with identical text, close offline and reconnect | 3/4 | 1/4 |
| Essay history and draft recovery | 3/4 | 4/4 |
| Two tabs editing different fields | 1/4 | 4/4 |
| Keyboard reorder and focus after move | 4/4 | 4/4 |
| Interleaved undo via keys | 0/4 | 4/4 |
| Interleaved undo via browser | 0/4 | 1/4 |
| No text-box warnings or overflow | 3/4 | 2/4 |
| No detected glyph overlap or overflow at four widths | 4/4 | 4/4 |
| No horizontal overflow across sampled widths | 2/4 | 3/4 |

## What activated

The frozen 2.17.38 hook delivered 1,072 characters. It covered project-scoped edits, preedit exclusion, draft preservation and outbox behavior. It omitted the more specific guidance for restoring focus after Send, isolating native editor history and offering alternate drafts after a conflict. The benchmark remains unchanged. Research 187 evaluates a separate routing candidate on prompts only.

## How to review

Rate the design before opening the task. Solo gives one side the full available width. Submit saves your response locally. Recorded test offers keyboard and browser Undo, confirmation or cancellation during composition, and deliberate repeat messages. Recordings come from the original standalone apps in Edge. Live panels have separate simulated storage. One app creates nested text editors via contentDocument, which is unavailable in the sandbox. Only its preview uses a shadow root for each text area. This can affect browser Undo. The original scoring files are unchanged.

## Scoring notes

For conflict tests we replaced the same draft in another tab during Japanese composition. We closed the second tab then the first. On cancellation the newer edit should reopen. On confirmation both versions should be available. Each case ran twice per app with separate storage. The primary result requires successful retrieval twice, no observed send or sampled unfinished text and successful cancellation recovery twice. Edge CDP reports untrusted composition end. Hardware IME behavior may differ.

We checked the controls after reopening. One app offered Review recovered edit. The initial select-only reader missed it. Both confirmation trials were repeated on the original build to exercise this button. The report separates dropdown and button retrieval. We preserved earlier observations. One control requires a modal editor. Simultaneous switching is unavailable there and counts as incomplete in the combined workflow. This is not evidence of a broken Undo implementation.

Three builds kept the queued draft visible and disabled sending when the identical text replaced the whole selection. The longer interruption sequence could not proceed in those cases. The separate follow-up cleared the text first and typed each character. All eight apps then delivered both copies. The latter test includes reconnect and reopening. It does not close the offline tab before delivery.

The original layout scan used widths of 390, 600, 900 and 1280 pixels. For flagged word pairs we measured pixel differences when independently highlighting each text range in black and white. None of the 19 poster pairs shared pixels above the threshold. Calibration detected 2,005 shared pixels for overlapping sample text and zero for separated words. This screen cannot rule out clipping, SVG or canvas issues, or collisions introduced by interaction. A separate sweep checks page width after resize. The result reflects only sampled widths.

Median generated output was 23,187 tokens with the skill and 17,677 without. Some Astra skill runs included failed commands and still produced valid standalone HTML. Automatic activation means the harness supplied the inline response. Eight builds on one reused workflow are insufficient to estimate a general win rate. Run the scripts with the surrounding local study folders available. The archive excludes votes.

Across 57 widths, two unaided apps overflowed at 320 and 336 pixels. One skill build overflowed at sampled widths from 601 to 641 pixels, including 38 pixels at the 607-pixel split view. Use Solo for that panel. We preserved the issue in the original. All 16 live panels accepted typing and all 416 replay rows matched. Disposable ballot checks passed including retry.
