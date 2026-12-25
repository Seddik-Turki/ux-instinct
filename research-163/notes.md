## What changed

The frozen hook returned a 1,423-character inline cue on the same synthetic museum prompt. It now isolates editing history, asks the agent to keep the frame and replace the matching input after a successful Send, and includes offline delivery state. Study 157 routed to an outbox and gallery fallback. Some hosted tool calls failed, but all four new builds returned usable HTML. The comparisons measure the delivered inline response. They do not establish host discovery or isolate the effect of a particular sentence.

All four new builds passed the primary outcome, including the native keyboard and browser history tests after Send. Study 157 had no passes in either arm. All four new builds also passed immediate typing and undo to empty at variable granularity. There are only two outputs per model and a single prompt used during development. Results need confirmation on new tasks. Human design preference remains separate.

Initial captures fit at 320, 360 and 390 px. Visible outer-page text checks found no collisions at 390, 600, 900 and 1280 px. On a 390 px screen two always-visible wall-label fields had 11 to 13 px more content than their inner height. Opening an additional editor exposed 81 px of scrollable text. This limits how much a reader can see without scrolling. It is not counted as page overflow.

## Verification notes

Two initial browser actions timed out during the rapid typing and offline interruption tests on Astra. Both probes passed on the same files when repeated without changing the tests. Initial records are retained. A gallery-only storage adapter forwards parent writes to the child editor before delivery acknowledgement. One initial preview comparison also read obsolete result filenames. With those corrected, the Send and follow-up typing results matched the original files on all four apps.

The galleries passed 1,280 replay checks at two widths and disposable Submit checks. Submit requires the local review hub. No user vote records are packaged. Scripts use adjacent local study directories.

The first live pass logged a postMessage call to a missing frame. Gallery adapters now skip detached frames. A repeat at 390 and 1280 px found no page errors in 32 panel visits. All revised panels restored both fields. One unassisted build lost the draft after reopen at both widths. The frozen model outputs were not edited.
