# Waxwing · Release desk

[Blind comparison](http://127.0.0.1:48731/173/Review)

Freeze 2.17.34 before examining routing. No prompt tuning or quality retries. Two fresh runs per arm and model on Astra 6.3 and Sol 6.2 medium. Supply the automatic hook response inline for the skill arm even if empty. No extra design skill. Shared HTML constraints. Separate visual preference from the behavioral outcome. This is a new brief in a domain used in the routing tests.

Primary outcome follows Airshift. Keep edits and drafts separate across albums, reopening and two tabs. Preserve post-send undo and redo via browser commands and keyboard. Continue typing on Send online and offline. Deliver queued messages once while preserving the next draft. Keep intentional repeats across offline close and reconnect. Secondary tests cover focus changes, history across fields, same-draft conflicts, responsive fit, immediate close and reorder persistence. If manual reordering is absent, record it explicitly.

| Test | Without | 2.17.34 |
|---|---:|---:|
| Continue typing online | 4/4 | 4/4 |
| Continue typing offline | 4/4 | 4/4 |
| Notes history, switching and reopen | 2/4 | 4/4 |
| Two tabs edit different fields | 0/4 | 4/4 |
| Post-send undo with keys | 0/4 | 4/4 |
| Post-send browser undo | 0/4 | 4/4 |
| Queue once with a newer draft | 2/4 | 4/4 |
| Close offline with repeated messages | 2/4 | 4/4 |
| Primary outcome | 0/4 | 4/4 |
| Immediate typing | 4/4 | 4/4 |
| Choose notes after sending | 4/4 | 4/4 |
| Same draft across tabs | 0/4 | 4/4 |
| Reorder and reopen with both edits | 2/4 | 4/4 |
| Fits 320, 360 and 390 | 2/4 | 3/4 |
| One undo clears entire typed draft and redo restores it | 2/4 | 1/4 |
| One undo then redo restores typed draft | 4/4 | 4/4 |
| Undo to empty with variable steps | 0/4 | 4/4 |
| Keyboard reorder, focus and reopen | 4/4 | 4/4 |
| Interleaved fields, shortcuts and browser | 0/4 | 4/4 |
| Close on last key | 2/4 | 4/4 |
| Close after one second | 2/4 | 4/4 |

## Review

Rate design first, then use the task and recorded steps. Try switching albums or reopening with a draft in progress. Use the keyboard movement replay for the actual key each version supports. Submit records your choices on the local hub. The skill version was frozen before inspecting the automatic route. Neither condition received a separate design skill.

## Findings

Both Astra 6.3 and Sol 6.2 produced two builds per condition. The revised skill passed the full workflow in all four builds. Every unassisted app failed both the post-send history test and the independent two-tab edit test. The two unassisted Sol apps also lost offline drafts, even with a one-second pause. Immediate close means no deliberate wait after the last key. Browser shutdown still takes time.

All builds moved tracks by keyboard and kept focus on the moved item. Seven used Enter on a move control in the test. One used Down on a handle. This does not prove other keyboard paths are absent. The hook recognized writing and chat but did not supply the explicit keyboard cue for change the track order. Study 174 explores that wording separately. These results provide no evidence that the extra cue is needed to make a basic move possible.

Undo granularity varied. In three skill builds a single Undo removed only part of the new typed draft. All four skill builds returned safely to empty, with an extra Undo and Redo. The result after one Undo alone would have been misleading.

Three apps exceeded the 320 px viewport by 2, 19 and 37 px. All Send controls passed the center hit test in the offline layout checks once the chat view was open. For nested frames the hit test covers the control within the frame. It cannot detect every overlay in the host page. Visual quality remains a human judgment.

Median reported output rose from 18,272.5 to 25,210.5 tokens, about 38%. Median uncached input was 3,574 vs 14,368. The automatic instruction was 1,423 characters. Context and failed command attempts affect the reported totals. This is a real cost concern for the next test.

## Scope and reproduction

The new brief used a record-label setting already represented in routing cases. Treat the eight builds as a small transfer test on one browser engine. The hook output was supplied automatically by the harness. This measures implementation after activation. It cannot establish discovery without that hook.

All original files were tested separately from the preview. The preview forwards simulated parent storage writes to embedded editors. Before that correction one preview kept the old draft after sending. All eight then matched the Send measurement. Some tests needed to open panels explicitly. Superseded measurements remain as .initial files. No generated source was modified.

Use the local hub for Submit. The archive includes generated pages and the frozen package. Run the scripts in this workspace with neighboring research folders available.

The two-width live test matched draft recovery from the original apps in all 16 panels. All 960 recorded rows matched. The disposable vote test covered partial results, updates, persistence, failure and retry.
