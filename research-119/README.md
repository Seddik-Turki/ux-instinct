# Folklore · Notes and messages

[Open blind comparison](http://127.0.0.1:48731/119/Review). Judge design before opening the task. Submit stores the ballot on this machine. The standalone gallery runs without the inbox.

Folklore development study. Same podcast brief, two builds per model and arm at medium reasoning. Astra 6.3 and Sol 6.2. Compare no skill to automatic local hook output injected inline (2.17.19). No extra design skill, no quality retries. Separate design and behavior votes. Primary: enter notes then a chat draft, undo notes first, undo draft, redo both, preserving the other field and focus. Separate probes: switch episodes while typing, reopen after interruption, send offline and reconnect twice, prevent undo resurrecting sent text. Check 390 and 1280 CSS pixels. Do not score unmeasured tasks as passes.


| Test | No skill | Revised |
|---|---:|---:|
| Keyboard undo notes first | 0/4 | 4/4 |
| Keyboard undo and redo both | 0/4 | 4/4 |
| Browser command undo and redo both | 0/4 | 1/4 |
| Switch away and back | 4/4 | 4/4 |
| Reopen notes and draft | 4/4 | 4/4 |
| Both changes across tabs | 0/4 | 4/4 |
| One copy after reconnect | 4/4 | 4/4 |
| Sent once and composer empty on reopen | 4/4 | 4/4 |
| Latest unsent draft survives reconnect | 4/4 | 4/4 |
| Exclude provisional composition | 0/4 | 4/4 |
| Confirm and undo composition | 4/4 | 4/4 |

Each score is one run on each original, unedited app in offline Edge. No output retries or additional design skill. Local automatic routing generated the inline context for hosted runs. Each pair uses the same synthetic brief. Eight builds on one development brief are not a general population sample.

Keyboard tests send Ctrl+Z and Ctrl+Shift+Z. Browser command tests dispatch the browser's Undo and Redo commands via CDP without the shortcut. Every step must preserve focus and both expected field values. The two-tab test edits notes in one tab, edits chat in the other, closes both and opens a fresh tab. The queued test sends while offline, replaces the composer with another draft and reconnects twice. It checks for one copy of the original, zero copies of the new draft and an intact unsent draft on reopen. Composition checks use Japanese text with CDP. Provisional text must stay out of localStorage. Confirmed text must appear in the appropriate control and storage and undo correctly.

## Preview limitations

The live gallery uses simulated localStorage per panel. One app creates its own nested textarea documents by calling contentDocument. The opaque preview sandbox does not permit this access. The isolated preview adapter in bridge.js sends field state and edit commands through source-checked messages while leaving native textareas in separate frames. The original standalone app is used for scoring. The adapter is limited to the preview and can change event timing. Timings, browser context and keyboard behavior can differ from a physical device. The reproduction scripts depend on the original workspace. No user submissions are included.

The desktop and phone checks used 1280 and 390 CSS pixels. All eight standalone builds fit both page widths. No text collision was confirmed in the initial phone captures. These checks cannot establish a visual winner.

On the native command test, two skill builds handled both Undo steps but failed to redo. One failed from the first Undo. Only the skill build that used separate native editing documents passed all four steps. This is an association in a small sample. The same build required the preview adapter. Another skill build kept the queued text visible until reconnect. It still delivered exactly once and preserved new unsent typing.

Original standalone files are retained for inspection. Use a disposable offline context per build when reproducing tests. The browser probes use isolated contexts and blocking network rules. A failed preliminary browser launch on a blank page was replaced by an offline synthetic page to test the sandbox. All measurements are local. No retries based on quality.
