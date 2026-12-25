# Marquee · Undo after switching screenings

[Without vs current](http://127.0.0.1:48731/192/Review) · [Previous vs current](http://127.0.0.1:48731/192/Revision)

Marquee transfer probe. Reuse all twelve unchanged builds from 189, including historical controls and v2.17.38. No generation or tuning. Distinguish rapid switching, empty undo, redo and durability. Use one clean Edge context per case and run twice. Compare the two top models only.

Enter a marker in Night Bus and switch immediately to Side Streets. Enter a different marker. Undo twice then redo twice. Check the second field at every step and check the first on return. Close and reopen. Check both independently and look for draft leaks into chat. Use the existing Save button where required for essay changes. Else switch without explicit blur or sleep. Test keyboard and browser history separately for chat and prose. Measure actual input-to-switch timing. The test does not require Undo to survive switching away and back. Keep appearance votes separate.


| Scenario | Without | 2.17.38 | 2.17.39 |
|---|---:|---:|---:|
| Chat via shortcuts | 0/4 | 4/4 | 4/4 |
| Essay via shortcuts | 0/4 | 4/4 | 4/4 |
| Chat via browser commands | 0/4 | 1/4 | 4/4 |
| Essay via browser commands | 0/4 | 1/4 | 4/4 |
| Both fields and both input methods | 0/4 | 1/4 | 4/4 |
| Both essays recovered after browser commands | 4/4 | 1/4 | 4/4 |
| Both drafts recovered after browser commands | 0/4 | 1/4 | 4/4 |
| No text posted in sampled transcripts | 4/4 | 4/4 | 4/4 |
| Sequential keys, exact single-step grouping | 0/4 | 4/4 | 3/4 |
| Sequential keys, correct recovery allowing different grouping | 2/4 | 4/4 | 4/4 |
| Wrong thread text observed with sequential keys (lower is better) | 2/4 | 0/4 | 0/4 |
| Wrong thread text after reopening with sequential keys (lower is better) | 1/4 | 0/4 | 0/4 |
| Wrong thread text after reopening with browser commands (lower is better) | 3/4 | 0/4 | 0/4 |
| Sequential keys through empty history and reopen | 2/4 | 4/4 | 4/4 |
| Wrong thread marker across empty history (lower is better) | 2/4 | 0/4 | 0/4 |

## What this tests

The same twelve synthetic Marquee builds from round 189 were probed on a new task. Each arm contains two Astra 6.3 builds and two Sol 6.2 builds. The initial prompt did not request keyboard history. The two skill versions received automatic router output inline. This checks their generated behavior, not runtime discovery, and cannot separate model variance from guidance effects.

The first four rows require two clean runs each. Night Bus starts with Amber 715. Side Streets gets Violet 826. In the main test each marker is inserted in one action. The second field should return to baseline on Undo, stay there on a second Undo and return to Violet 826 on the first Redo. It must stay focused. On returning to Night Bus and then reopening both screenings, the expected text must still be present in each. Programme changes use explicit Save where required. Browser commands run through Edge's debugging interface. Switch timing includes any Save click and Playwright action waits. No deliberate delay precedes the switch.

The Chat text recordings are separate diagnostic runs showing the first 36 characters of each composer. The extra letter-by-letter run uses sequential browser key events 52 ms apart. Native typing groups may differ. The strict row requires one-step undo. The recovery row allows smaller undo groups, requires Undo to change the text and checks exact restoration after both Redos, on return and on reopen, with focus retained and no Amber 715 in the second chat. Two undos may never reach empty history with smaller groups. These exploratory checks do not replace the primary measure.

A wrong draft is a risk if the user sends it. No Send was requested. A wrong draft alone does not establish delivery. Transcript checks search the two visible conversation logs after reopening for the synthetic markers.

## Reviewing

Judge the layouts before opening the interaction task. These are historical designs, so recognition is possible. Recorded test uses the original files. The live previews emulate storage and isolate apps. Two builds use shadow DOM for preview compatibility. Browser history and focus may differ from standalone. Submit keeps the ballot in the local review hub. QA uses an isolated temporary database.

Keep the adjacent research folders and review-hub for reproduction. Use transfer.py for the two main passes, leak.py and third.py for detailed traces, keyevents.py for sequential typing, compare.py to assemble the galleries, panelcheck.py to compare live and standalone chat behavior and check_sequence.py to verify recordings. Reproduction requires a fresh output directory or archived results moved aside because probes skip existing observations.

## Follow-up and QA

Across 96 main runs the two repetitions agreed on all eight recorded states for each build and mode. The measured delay from the first insertion returning to the switch click completing was 15–157 ms. All unassisted builds recovered both essays in the browser test, although none restored the expected edit at every intermediate step. Three of four previous-version builds passed the keyboard route yet lost the second edit via browser commands. All four current builds passed both routes in both fields.

The exploratory boundary.py run types one key at a time and continues Undo until the second draft is empty. It tries one more Undo and then enough Redos to exhaust the stack. It checks for the first conversation's marker, focus, valid text prefixes and exact recovery after reopen. This is a separate measurement from the fixed-length recordings.

The gallery checker verified 2,816 table rows, both viewport widths and the step buttons. The main Review matched all 16 standalone chat traces over the first six steps. Revision matched 14 of 16. In both widths the earlier first Astra preview required the second Redo to restore the draft. Its original restored it on the first Redo. Use the recorded values when evaluating this behavior. Both Submit tests passed partial ballots, updates, persistence, flags, simulated failure, retry and a new ballot. The same historical designs appear here and in round 189. Human preference scores across these rounds should not be pooled as independent samples.
