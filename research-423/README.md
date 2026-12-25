# Lantern · writing, messaging and 3D retest

[Try the four blind pairs](http://127.0.0.1:48731/423/Review) or [compare the two skill revisions](http://127.0.0.1:48731/423/Revision). Vote on appearance first. Use Full screen A or Full screen B to keep your current edits. Escape returns to the comparison. The adjacent arrow opens a fresh, isolated tab. Use Submit votes or Ctrl+Enter from the review page. Ballots stay on this computer.

## What to try

- Click the first stained-glass screen. Tap Right once, hold it, release it, then undo twice. Try a very small drag close to the axle.
- Save a version. Change both texts, move the glass and start a chat draft. Restore the version, type a short word, undo twice and redo twice. Check the guide script, wall label, pose and draft separately.
- Send one message and paste a different draft. Undo twice and redo. Check both the composer and the thread. In the replay menu use Undo after Send to inspect a single insertion.

## Method

This is a targeted retest on the same single brief as research-419. There are two generations each from GPT-6.3 Astra and GPT-6.2 Sol per condition. The four new builds are reused in both comparisons. The original four controls and four 2.18.9 samples are unchanged. No repairs, rerolls or extra design skill. The 2.18.11 candidate automatically selected 1,336 characters of guidance on all four runs, up from 1,291. The model did not receive the scoring script. The writing and messaging sequences were known when the revision was written. These counts cannot establish generalization to an unseen app or a visual preference.

The original HTML ran in Edge with local storage. Offline recovery tests use browser connectivity changes and local state. No real server was involved. Live gallery copies are sandboxed. Recorded checks include reopening the original app. Tabs created from the gallery start fresh.

## Results


| Observed sequence | No skill | 2.18.9 | 2.18.11 |
|---|---:|---:|---:|
| Both glass screens dragged separately | 4/4 | 4/4 | 4/4 |
| Direct drag Undo and Redo for both screens | 0/4 | 4/4 | 4/4 |
| Right arrow tap, hold and two distinct Undos | 0/4 | 4/4 | 4/4 |
| Escape and tab switch cancel through release and reload | 0/4 | 4/4 | 4/4 |
| Local Undo in the focused writing field | 0/4 | 4/4 | 4/4 |
| Offline close, reopen, send remaining draft once | 2/4 | 4/4 | 4/4 |
| Send, insert a new draft, Undo twice, Redo and reopen | 0/4 | 4/4 | 4/4 |
| One restore returns both texts through reopening | 3/4 | 2/4 | 4/4 |
| Undo the restoration from either writing field | 0/4 | 0/4 | 4/4 |
| Type after restore, Undo twice, Redo twice | 0/4 | 0/4 | 4/4 |

The three usable baseline chat apps returned the sent text twice in the composer on Redo. The thread kept a single copy. One baseline Chat tab was blank because an SVG symbol and the panel shared an ID. It counts as incomplete. Three earlier apps saved versions per field, a valid interpretation of the brief. See research-419 for their separate recovery test.

None of the four new builds showed horizontal page overflow at the five tested widths. Check the thin glass panel from an oblique angle and the text spacing in split view. Some textures were slow to draw in headless Edge. Longer timeouts and serial checks resolved initial automation failures. A separate follow-up in research-424 found high drag sensitivity, including a 107° turn over 24 CSS pixels. Passing a drag test says little about fine control.

## Preview verification

Three generated apps used direct access to nested editors that browser sandboxing blocks. The live preview uses adapter.js via the review hub to relay editor events and commands between the corresponding frames. Sandbox permissions stay unchanged. The adapter only applies to the two 423 galleries. Timing and composition can differ. The frozen HTML and replay checks use the originals. The original blank Chat panel remains blank.

See audit.csv, boundary.csv, extra.csv, sent.csv and the original research-419 results. Each new run used 17,593–19,532 input tokens and 19,947–28,221 output tokens including the hosted environment. The inline cue is only one part of that input.
Both galleries passed 2,560 replay checks in total across desktop and phone widths. All 16 sides preserved edits across fullscreen transitions and opened in separate tabs. The original missing Chat panel was checked using writing instead. All four revised apps passed a separate restore, typing, double Undo and double Redo check inside sandboxed previews. Ballot testing used a temporary database.
