# Culture Club · Recipe notebook

[Open blind A/B review](http://127.0.0.1:48731/122/Review). Rate design before opening the recorded tests. Select Two open tabs, Recipe editing or Offline send. Submit stores the ballot locally. Standalone files have no review inbox.

First transfer test for 2.17.20. New brief frozen before routing. No request for undo, browser controls, implementation of fields, drafts, autosave, crash handling, keyboard behavior, design skills or layout. Generate two builds per condition and model with counterbalanced order, no quality retries, both models at medium reasoning. Compare absent vs locally computed inline hook context, including an empty hint if no activation. Score on original builds in isolated Edge. Primary endpoints are native browser undo and redo across method and chat, and isolation of method and chat edits across tabs. Secondary measures include keyboard history, project switch and reopen, offline queue, Tab traversal, IME, and yield changes with draft and method in progress. Record unavailable controls and harness issues separately. Preserve interactive blind comparisons and recorded text transitions. No changes to the skill before scoring.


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
| Keyboard history in both fields | 0/3 | 0/2 |
| Browser history in both fields | 0/3 | 0/2 |
| Empty method history leaves chat alone | 0/3 | 0/2 |
| Tab forward and back | 3/3 | 2/2 |
| Keep IME preedit local | 1/3 | 2/2 |

## What happened

The automatic hook selected messaging and offline queue guidance. The phrase about editing title, yield and method did not trigger editing guidance. All four skill builds received the same local hook text inline. The original request never specified a textarea. This measures automatic routing on a fresh scenario and does not isolate the effect of the earlier native history recommendation.

Some apps put recipe editing in a modal dialog. In those builds chat is unavailable during editing. Simultaneous history, Tab traversal and auxiliary IME results are excluded there. See the denominators. In all apps the common sequence starts with a chat draft, edits the recipe, undoes and redoes the method, saves, increases yield, switches recipes, returns and reopens. Yield success requires a visible quantity and ingredient list change and both texts preserved. It does not certify the arithmetic of every quantity. The cross-tab probe saves a method in the first tab and writes a draft in a previously opened second tab. It closes both, opens another and checks each field. Offline sending is tested with a new draft after Send and two reconnects.

The recorded tests summarize offline runs in Edge. The live frames have isolated simulated storage, so they are unsuitable for measuring multi-tab coordination. The archive contains unedited generated apps and synthetic measurements. Reproduction scripts use neighboring research folders in the original workspace. No votes or user data are included.

Both two-tab passes agreed for all eight builds. These repeats check consistency on the same artifacts. They do not increase sample size. Only five builds allowed editing both fields together. Every one failed the interleaved undo check, even though all eight passed the simpler single-field sequence.

The live gallery accepted typing and reopened the method in all 16 mobile and desktop checks. Drafts returned in 12 of 16. No page overflow was detected. One app had a 13px Edit recipe label with measured contrast of 1.11 to 1 at 390, 600 and 1280 pixels. The visual defect remains in the original for blind review. These checks cannot rule out text collisions in other states or establish design preference.
