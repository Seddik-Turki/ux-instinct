# Airshift · Radio production

[Previous vs revised](http://127.0.0.1:48731/170/Revision) · [Blind comparison](http://127.0.0.1:48731/170/Review)

Airshift development retest. Generate four apps with frozen 2.17.33 using the exact same brief as study 167. Pair by model and run with unassisted and 2.17.32 apps. Astra 6.3 and Sol 6.2 medium, no additional design skill or quality retries. Use the automatic hook output inline. Keep the original primary outcome. Include keyboard reachability, focus and saved order as secondary measures. A repeated prompt and historical controls limit inference.

Primary outcome matches study 163. Save a script change with an unsent draft, reopen with both fields, preserve independent changes across tabs, queue and deliver once with a later draft, survive offline close and reconnect with intentional repeats, keep chat history safe after Send with shortcut and browser undo and continue typing after clicking Send online and offline. Secondary measures include immediate typing, changing focus, variable undo granularity, same-draft conflicts, fit and preservation of edits during a running order change. Keep visual preference separate. Use original files for measurements. No access to other projects.

| Test | Without | 2.17.32 | 2.17.33 |
|---|---:|---:|---:|
| Continue typing online | 4/4 | 3/4 | 4/4 |
| Continue typing offline | 4/4 | 3/4 | 4/4 |
| Script history, switching and reopen | 4/4 | 4/4 | 4/4 |
| Two tabs edit different fields | 0/4 | 4/4 | 4/4 |
| Post-send undo with keys | 0/4 | 0/4 | 4/4 |
| Post-send browser undo | 0/4 | 0/4 | 4/4 |
| Queue once with a newer draft | 4/4 | 4/4 | 4/4 |
| Close offline with repeated messages | 4/4 | 4/4 | 4/4 |
| Primary outcome | 0/4 | 0/4 | 4/4 |
| Immediate typing | 4/4 | 3/4 | 4/4 |
| Choose script after sending | 4/4 | 4/4 | 4/4 |
| Same draft across tabs | 0/4 | 4/4 | 4/4 |
| Reorder and reopen with both edits | 4/4 | 4/4 | 4/4 |
| Fits 320, 360 and 390 | 2/4 | 3/4 | 4/4 |
| One undo clears entire typed draft and redo restores it | 2/4 | 4/4 | 2/4 |
| One undo then redo restores typed draft | 4/4 | 4/4 | 4/4 |
| Undo to empty with variable steps | 0/4 | 0/4 | 4/4 |
| Keyboard reorder, focus and reopen | 4/4 | 4/4 | 4/4 |
| Interleaved fields, shortcuts and browser | 0/4 | 0/4 | 4/4 |

## How to review

Try Review first. Rate the design before expanding the task. In Dawn Patrol, change the script and type an unsent chat message. Return to the script and press Ctrl+Z. Watch both fields. Check the recorded keyboard movement test to see which key each app supports. Use Submit to save a partial or complete vote locally. Revision reuses the candidate apps and compares them against the previous skill. Those votes are not independent replications.

## What changed

Version 2.17.32 selected outbox, chat and sorting. Its combined editor guidance did not run alongside sorting. The referenced local checks failed in the hosted runs. Version 2.17.33 returns the relevant checks inline when the brief includes prose, chat and a sortable list. It suggests keyboard moves on handles, stable item identities and focus, and isolates the two native editing histories in a plain standalone HTML app. See study 168 for the development cases and installation tests.

Every new app implemented Alt+Up and Alt+Down on handles. All retained focus on the moved item. The earlier apps already supported movement by Down or a move button. The gain here is consistency, not a higher keyboard success rate.

Each new app preserved unsent chat text when Undo targeted the script, both via keyboard and browser commands. All eight historical apps undid the chat draft on browser Undo. One unassisted app handled the shortcut correctly. After Send, two new apps undid typed text in smaller units. All four reached empty safely and restored the last unit. The original apps could reinsert the previous message twice into the composer. No duplicate delivery was observed in that test.

All four revised apps fit the three narrow widths, and each Send button was reachable at its center during the offline test. The geometry test flags tight, stacked words in one design's cover artwork. The lettering touches at some sizes. Check the actual design in the gallery. Fit alone cannot establish visual quality.

## Cost and limits

Median reported output was 17,557 tokens without, 19,267 with 2.17.32 and 21,348 with 2.17.33. Median uncached input was about 4,207, 8,588 and 15,682 respectively. The hook itself grew from 557 to 1,414 characters. These totals include execution context, failed tool calls and caching effects. They cannot isolate the text cost of the skill.

This repeated brief informed the routing change. Test new prompts before claiming broad improvement. Four runs per condition are descriptive. The same browser engine ran every interaction. The application tests ran on the original HTML. The preview sandbox simulates storage. The recorded interleaved test is exploratory. Script and chat were edited in that order, then Undo and Redo each targeted script first and chat second. The study 167 notes document corrections to the original rich-text test.

The archive includes source apps, results, the skill candidate and review pages. Use the neighboring study folders and review hub for reproduction. The candidate is not installed globally.

The two galleries passed checks on 32 live panels and 1,792 recorded rows at 390 and 1280 pixels. Both passed the disposable ballot suite, including failure and retry. All 12 preview Send tests matched the original files. A separate routing check in study 171 found the combined cue on 6 of 10 new applicable prompts and none of 10 exclusions. Those are recognition checks only.
