# Plinth · Exhibition desk

[Previous vs revised](http://127.0.0.1:48731/163/Revision) · [Blind comparison](http://127.0.0.1:48731/163/Review)

Plinth development retest. Generate four apps with frozen 2.17.32 and the unchanged museum prompt. Pair by model and ordinal with study 157 unassisted apps and 2.17.30 apps. Astra 6.3 and Sol 6.2 medium, no additional design skill or quality retries. Use the local hook output inline. Compare the same primary endpoint as 157. Separately score the variable-length undo test, instant typing and fit at 320 to 390 pixels. Design is a human vote. Historical comparators and a repeated prompt limit inference.

The primary endpoint requires editing the wall label while retaining a chat draft, reopening with both edits, keeping independent edits from two tabs, protecting the next draft while delivering a queued message once, surviving an offline close with intentional repeats in separate exhibits, preserving native chat undo after Send, and continuing to type without clicking after Send online and offline. Also measure separately whether immediate typing or deliberate changes of focus are respected. Report initial phone fit and human design votes separately. Use original files for scores. Live galleries may use storage adapters.

| Test | Without | 2.17.30 | 2.17.32 |
|---|---:|---:|---:|
| Continue typing online | 4/4 | 3/4 | 4/4 |
| Continue typing offline | 4/4 | 3/4 | 4/4 |
| Label history, switching and reopen | 3/4 | 4/4 | 4/4 |
| Two tabs edit different fields | 1/4 | 4/4 | 4/4 |
| Post-send undo with keys | 0/4 | 0/4 | 4/4 |
| Post-send browser undo | 0/4 | 0/4 | 4/4 |
| Queue once with a newer draft | 3/4 | 4/4 | 4/4 |
| Close offline with repeated messages | 3/4 | 4/4 | 4/4 |
| Primary outcome | 0/4 | 0/4 | 4/4 |
| Immediate typing | 4/4 | 2/4 | 4/4 |
| Choose label after sending | 4/4 | 4/4 | 4/4 |
| Same draft across tabs | 0/4 | 4/4 | 4/4 |
| Fits 320, 360 and 390 | 3/4 | 2/4 | 4/4 |
| One undo clears entire typed draft and redo restores it | 3/4 | 1/4 | 3/4 |
| One undo then redo restores typed draft | 4/4 | 4/4 | 4/4 |
| Undo to empty with variable steps | 0/4 | 0/4 | 4/4 |

## What changed

The frozen hook returned a 1,423-character inline cue on the same synthetic museum prompt. It now isolates editing history, asks the agent to keep the frame and replace the matching input after a successful Send, and includes offline delivery state. Study 157 routed to an outbox and gallery fallback. Some hosted tool calls failed, but all four new builds returned usable HTML. The comparisons measure the delivered inline response. They do not establish host discovery or isolate the effect of a particular sentence.

All four new builds passed the primary outcome, including the native keyboard and browser history tests after Send. Study 157 had no passes in either arm. All four new builds also passed immediate typing and undo to empty at variable granularity. There are only two outputs per model and a single prompt used during development. Results need confirmation on new tasks. Human design preference remains separate.

Initial captures fit at 320, 360 and 390 px. Visible outer-page text checks found no collisions at 390, 600, 900 and 1280 px. On a 390 px screen two always-visible wall-label fields had 11 to 13 px more content than their inner height. Opening an additional editor exposed 81 px of scrollable text. This limits how much a reader can see without scrolling. It is not counted as page overflow.

## Verification notes

Two initial browser actions timed out during the rapid typing and offline interruption tests on Astra. Both probes passed on the same files when repeated without changing the tests. Initial records are retained. A gallery-only storage adapter forwards parent writes to the child editor before delivery acknowledgement. One initial preview comparison also read obsolete result filenames. With those corrected, the Send and follow-up typing results matched the original files on all four apps.

The galleries passed 1,280 replay checks at two widths and disposable Submit checks. Submit requires the local review hub. No user vote records are packaged. Scripts use adjacent local study directories.

The first live pass logged a postMessage call to a missing frame. Gallery adapters now skip detached frames. A repeat at 390 and 1280 px found no page errors in 32 panel visits. All revised panels restored both fields. One unassisted build lost the draft after reopen at both widths. The frozen model outputs were not edited.
