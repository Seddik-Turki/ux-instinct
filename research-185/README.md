# Waxwing · Recovering alternate edits

[Without vs revised](http://127.0.0.1:48731/185/Review) · [Earlier vs revised](http://127.0.0.1:48731/185/Revision)

Waxwing conflict development retest. Same brief as 173. Four builds with 2.17.38 and automatic inline hook, two per model. Compare by model and run to the original controls and 2.17.34. This comparison includes intervening changes to reorder guidance. It cannot isolate one sentence. No design skill, additional UX hints or quality retries.

Primary. After a concurrent edit during IME composition, cancel must recover the newer draft after closing both tabs, and confirmation must allow retrieval of both versions using visible controls after reopening. Check both with a second run. Require no preedit sampled in storage and no sends. Record mere storage separately. Repeat study 183 with the same closing order. Secondary. Check post-send typing, isolated editor history, keyboard reorder, offline delivery and visual fit. Keep preference blind.

| Test | Without | 2.17.34 | 2.17.38 |
|---|---:|---:|---:|
| Cancel restores newer draft twice | 0/4 | 4/4 | 4/4 |
| Both fragments stored twice | 0/4 | 3/4 | 4/4 |
| Recovered alternate in repeat | 0/4 | 1/4 | 4/4 |
| Conflict recovery | 0/4 | 1/4 | 4/4 |
| Typing after Send | 4/4 | 4/4 | 4/4 |
| Typing after offline Send | 4/4 | 4/4 | 4/4 |
| Offline close and reconnect | 2/4 | 4/4 | 4/4 |
| Notes history and draft recovery | 2/4 | 4/4 | 4/4 |
| Two tabs editing different fields | 0/4 | 4/4 | 4/4 |
| Keyboard reorder and focus after move | 4/4 | 4/4 | 4/4 |
| Interleaved undo via keys | 0/4 | 4/4 | 4/4 |
| Interleaved undo via browser | 0/4 | 4/4 | 4/4 |
| No DOM collisions or overflow | 4/4 | 4/4 | 4/4 |

## Reading the comparison

Rate the opening design first. Submit stores responses on the local review hub. In Recorded test, choose Confirm composition and advance to step six. The table shows the text retrieved by choosing the other version from a visible select. The panels are independent, so use the recording to see actual shared storage across tabs. Live panels simulate storage and may differ from standalone apps.

## Evidence and limits

We ran each conflict twice in fresh offline Edge contexts. Each run began with Demo 910. Tab one began composing 仮入力 and tab two replaced its draft with Remote 427. Tab one then cancelled or confirmed 確定文. Tab two closed before tab one. In a fresh tab we inspected the draft and the visible choices. Both storage fragments alone are insufficient for the recovery score. It also requires the expected newer draft after cancellation, no observed sends, no sampled preedit and a successful selection of the other draft. The original historical test checked selection only on the repeat. All four new apps also retrieved the other draft in the first run. Replays show the repeat.

The browser simulation emitted trusted composing input and an untrusted composition end event. The storage scan may miss encoded text or brief writes. The selector test may miss a different recovery mechanism. The mobile screenshots and DOM checks cover the initial view. They cannot establish preference. No prompts mentioned the conflict. No generated HTML was changed. One adapter needed the conversation locator inside its editor frame. A narrow preview also needed the Artist chat toggle. Superseded readings are preserved.

The two models generated four new builds. Median output was 21,303.5 tokens against 25,210.5 for the previous candidate and 18,272.5 without the skill. New runs reported two to three failed commands each and still returned valid apps. Automatic activation used inline hook text. The trial does not establish unassisted skill discovery. This is one reused brief and the prior candidate predates a keyboard reorder change.

Reproduction requires the adjacent research folders. The archive contains original apps, recorded data, the frozen package and test scripts. It excludes votes.

All 352 replay rows matched the captured values across both widths and both comparisons. All 32 live editor checks accepted typing without horizontal overflow after waiting for the responsive chat button. Disposable ballots passed submission, update, persistence, failure and retry checks.
