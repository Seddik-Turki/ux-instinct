# Culture Club · Recipe notebook

[Open blind A/B review](http://127.0.0.1:48731/124/Review). Rate design before opening the recorded tests. Select Two open tabs, Recipe editing Offline send, Keyboard undo or Browser undo. Submit stores the ballot locally. Standalone files have no review inbox.

Same-brief follow-up to 122. Freeze 2.17.21 and generate only the four revised builds, two independent runs each on Astra 6.3 and Sol 6.2 with medium reasoning. Use the original four unmodified controls and retain the previous candidate for context. Same prompt and scoring as 122, no quality retries. Exclude modal-only editors from simultaneous history counts. Report modal use separately. Review appearance independently before interaction. This is a targeted retest on a known prompt with historical controls and cannot establish generalization.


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

## What happened

The 2.17.21 automatic hook now selected field history guidance alongside draft recovery and queue handling. The four controls are historical builds from study 122. All four new builds received the local hook output inline. This retest measures the combined effect of the revised guidance and generation variability. It does not isolate the effect of the wording.

Some apps put recipe editing in a modal dialog. In those builds chat is unavailable during editing. Simultaneous history, Tab traversal and auxiliary IME results are excluded there. See the denominators. In all apps the common sequence starts with a chat draft, edits the recipe, undoes and redoes the method, saves, increases yield, switches recipes, returns and reopens. Yield success requires a visible quantity and ingredient list change and both texts preserved. It does not certify the arithmetic of every quantity. The cross-tab probe saves a method in the first tab and writes a draft in a previously opened second tab. It closes both, opens another and checks each field. Offline sending is tested with a new draft after Send and two reconnects.

The recorded tests summarize offline runs in Edge. The live frames use scoped shadow DOM controls in place of child documents that cannot be read in an opaque sandbox. Native history can differ there. Use the two history recordings to compare unmodified applications. Live frames have isolated simulated storage, so they are unsuitable for measuring multi-tab coordination. The archive contains unedited generated apps and synthetic measurements. Reproduction scripts use neighboring research folders in the original workspace. No votes or user data are included.

## Arrow keys and visual checks

The additional movement check typed in chat, moved the caret left, focused yield, pressed Up and Down and compared both the quantity and the ingredient list. All four controls passed. Both revised Astra builds passed. Neither revised Sol build scaled with Up. All eight kept focus and the draft. The four generated skill builds used text inputs for yield. Separate browser history and quantity behavior need independent tests.

No opening-screen text-range collisions were flagged across 32 viewports. The detector ignores child document content and clipped or hidden text and cannot establish visual preference. The faint label noted in 122 is still present in a reused control.

All four new builds rely on same-origin child documents for their editors. The gallery cannot give them this access. The preview adapter uses scoped shadow roots, keeping the sandbox intact. Undo history isolation may differ. All behavioral scores and five recordings use original HTML. The original HTML and adapter are included. One build initially matched hidden inputs in other recipes. Invalid selector runs were excluded and rerun with visible fields only. No app was regenerated.
