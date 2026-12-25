# Culture Club · Recipe notebook

[Open blind A/B review](http://127.0.0.1:48731/126/Review). Rate design before opening the recorded tests. Select Two open tabs, Recipe editing Offline send, Keyboard undo, Browser undo or Quantity arrows. Submit stores the ballot locally. Standalone files have no review inbox.

Same brief retest of 2.17.22. Reuse the original four controls from 122. Two new builds per model with medium reasoning. No quality retries. Primary endpoint per new build is joint success on quantity Up and Down, keyboard and browser history in simultaneous editors, both edits after reopening two tabs and the unsent draft after offline send and reconnect. If an editor is modal the history test is unavailable and joint success is unproven. Check the unmodified app in an opaque preview before any compatibility adjustments. Retain the same interaction measures and blind comparison. Report design preference separately. This known prompt and historical controls do not establish generalization.


| Test | Without | With |
|---|---:|---:|
| Undo and redo method with existing draft | 4/4 | 4/4 |
| Both edits after saving method | 4/4 | 4/4 |
| Both edits after increasing yield | 4/4 | 4/4 |
| Switch recipes and return | 4/4 | 4/4 |
| Both changes on reopen | 2/4 | 4/4 |
| Method across tabs | 2/4 | 4/4 |
| Draft across tabs | 2/4 | 4/4 |
| Both across tabs | 0/4 | 4/4 |
| Offline send delivered once | 4/4 | 4/4 |
| New unsent text survives reconnect and reopen | 2/4 | 4/4 |
| Keyboard history in both fields | 0/3 | 4/4 |
| Browser history in both fields | 0/3 | 4/4 |
| Empty method history leaves chat alone | 0/3 | 4/4 |
| Tab forward and back | 3/3 | 4/4 |
| Keep IME preedit local | 1/3 | 4/4 |
| Quantity arrows and draft | 4/4 | 4/4 |
| Combined behavior | 0/4 | 4/4 |

## What happened

The 2.17.22 automatic hook now selected field history guidance alongside draft recovery and queue handling. The four controls are historical builds from study 122. All four new builds received the local hook output inline. This retest measures the combined effect of the revised guidance and generation variability. It does not isolate the effect of the wording.

Some apps put recipe editing in a modal dialog. In those builds chat is unavailable during editing. Simultaneous history, Tab traversal and auxiliary IME results are excluded there. See the denominators. In all apps the common sequence starts with a chat draft, edits the recipe, undoes and redoes the method, saves, increases yield, switches recipes, returns and reopens. Yield success requires a visible quantity and ingredient list change and both texts preserved. It does not certify the arithmetic of every quantity. The cross-tab probe saves a method in the first tab and writes a draft in a previously opened second tab. It closes both, opens another and checks each field. Offline sending is tested with a new draft after Send and two reconnects.

The recorded tests summarize offline runs in Edge. All new builds used nested editors with srcdoc. No editor replacement was needed. The gallery accepted two individually checked empty editor containers in one build while retaining the opaque sandbox and external resource restrictions. Use the two history recordings to compare unmodified applications. Live frames have isolated simulated storage, so they are unsuitable for measuring multi-tab coordination. The archive contains unedited generated apps and synthetic measurements. Reproduction scripts use neighboring research folders in the original workspace. No votes or user data are included.

## Scope of the results

All four new builds passed the combined check. All four used native number inputs. In study 124, two of four revised builds had supported the full arrow sequence. This is a targeted development retest on a known prompt. The small sample and historical comparisons cannot prove that the new wording caused the improvement. One baseline used a modal editor, making simultaneous history unavailable. Combined success counts only builds that demonstrated every required behavior.

The movement check requires Up to increase the visible yield, change the ingredient list and keep the draft. Down must restore the previous values. Both keys must leave focus on yield. The serialized ingredients are compared as text. The check does not verify every ratio.

All four new builds initialized their editors in the opaque sandbox. One Astra app put Send inside its chat editor. The initial parent-page selector timed out. The rerun targeted its actual button. No build was replaced. The earlier preview adapter was unnecessary.

The 32 opening-screen layout checks flagged a clipped navigation label at 390 pixels. Its CSS uses inset(50%) to hide the label. The screenshot showed no visible collision. Another mobile build initially shows part of its third recipe tab in a horizontally scrollable list. The detector excludes text in nested editor documents and does not establish visual preference.

## Additional interruption test

Two independent trials per artifact appended a final word then requested a reload immediately after the browser input command returned. Both runs kept the complete draft on every new build and on two controls. The other two controls reopened with an empty chat field in both trials. Reload can run page lifecycle handlers. This does not establish recovery after power loss or process termination.

## Review harness

The first gallery attempt exposed a discrepancy. The host app had an in-memory store but child editors could see only a volatile fallback. In both Sol builds this lost both edits on simulated Reopen despite successful standalone persistence. See original-live.json. The updated preview initializes each nested editor from its panel's storage and relays changes by matching the sending frame and per-frame channel, keeping each A/B panel separate. The relay is asynchronous and does not simulate every storage event or tab conflict. Raw app HTML and standalone scores are unchanged. Reopen is a gallery simulation. Use the recorded tests for cross-tab evidence.

All eight revised live panels across 390 and 1280 pixels restored both fields after the gallery fix. In a separate desktop check all four revised panels delivered one offline message and retained the newer unsent text after reconnect and simulated Reopen. The two galleries use separate randomized sides and ballots.
