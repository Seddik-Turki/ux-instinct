## How to read the data

[Per-build results](results.csv) · [Language and layout](language.csv) · [Token counts](usage.csv)

The unit is a generated app, four per arm from one unseen brief, two per model. Within-app trials do not increase the number of independent generations. No extra design skill was included. Each assisted run received 1,382 characters through the local automatic inline hook. This tests the routed text rather than independent skill discovery. Neither visual preference nor design quality is inferred from functional checks.

### Editing and interruption

The plain trial uses chat alone. The same trial visits notes without a change. The changed trial edits notes with an unsent message visible. The pending trial undoes that message before changing notes. It then requires Redo, Undo and Redo in chat and a fresh tab with both edits intact. Notes use the visible save control where available and the application's own autosave otherwise. The recording uses browser focus on the composer before pressing the chat shortcut. Redo should restore the draft exactly once and keep it private.

All eight apps handled ordinary Undo and Redo in chat alone. After an actual note change the four controls still showed the draft, but none retained the correct Undo and Redo sequence. The four assisted apps did. In the pending trial all four assisted apps restored the phrase and retained both edits on reopening. No control restored the phrase. All eight kept the note edit and kept the unsent message out of the transcript.

### Arabic and English

The first test edits an Arabic word, uses Shift+Enter for an English second line, switches episodes and reopens. One control lost the draft on reopening and was tested with the text re-entered. One other control had a single-line input and did not support the full sequence. The original message and draft captures are in the review.

A separate check inserts both paragraphs in one operation. It compares the bounding boxes of the Arabic question mark and English period to letters on their own lines. I inspected the seven two-line sent captures. All seven placed the question mark correctly. Three controls placed the English period on the left of the English sentence. All four assisted builds put it on the right. This is a small sample with a short, unwrapped second line. It provides no assurance about other scripts, line wraps or devices.

### Preview and cost

Scored tests use hash-checked original HTML. The preview runs in a sandbox with simulated storage. Two apps accessed the parent window from nested editors. In their previews only, the child now uses the same journal logic against the per-app storage bridge. A preflight confirmed sending and switching in each preview. Two early tests of a temporary preview shell closed or timed out before navigation. A routed local fixture resolved those failures. No security flags were relaxed. The two reviewed empty iframe tags are explicitly allowed during initial inspection.

Median uncached input was 7,537.5 tokens without the skill and 15,184.5 with it. Median output was 18,783 and 20,465 respectively. The assisted runs logged 11 unsuccessful command attempts. Cache and tool usage differ, so these values cannot isolate the token cost of the prompt alone.

One phone navigation style let English episode text extend beyond its own button at six sampled widths. It still fit inside the page. [Compare a separate CSS adjustment](http://127.0.0.1:48731/248/Review). It is excluded from all scores.

### Limits and verification

Both models received the same synthetic user prompt. Every app passed the 57-width page check. The separate long reference fit inside the log in 32/32 checks. These results cannot rule out local clipping, text on artwork or poor aesthetics. Timer probes encountered no held setTimeout callback on the send path, so no slow-network conclusion is supported. Data are simulated in one browser and do not establish network, device or server reliability.

Three controls showed the wrong project's marker in the second conversation in the browser Redo test. All four revived previously sent text on browser Undo. None of the assisted apps showed either issue in these tests.

The gallery replay matched 3,216 table rows across desktop and phone widths. All 30 draft and sent screenshot placements were checked against the original PNG files, including enlargement and Escape. All 32 live chat switching and history trials matched their recorded counterparts. The temporary ballot server verified Submit, updates, persistence, flags, failure and retry. No testing ballot was sent to the live gallery.

To reproduce the follow-up measurements run trial.py, language.py, punctuation.py, smoke.py and outcomes.py alongside the individual tests in schedule_checks.py. Build with compare.py, then check_sequence.py, panelcheck.py Review, panelcheck.py Review visit, live.py, verify_images.py, ballot_test.py and report.py. The local suite relies on the shared preview harness from earlier studies. The archive is a study snapshot and does not bundle all those dependencies.
The pending Redo test also matched all 16 live panels through the final keystroke at 390 and 1280 pixels. Closing and reopening was checked separately in the original runs.
