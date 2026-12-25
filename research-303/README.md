# Kiln · competing drafts and interruption recovery

[Try four blind pairs](http://127.0.0.1:48731/303/Review) · [Brief](brief.txt) · [Protocol](protocol.md) · [Results](summary.csv) · [Usage](usage.csv)

Rate the design first. In Try conflicting drafts, open Juniper. If Birch 416 opens, look for Hazel 527. Otherwise look for Birch. For descriptions, save the other version without typing, reopen and switch back. For chat, send the alternative and check the conversation. The practice area discards changes on Done. Use the review's Submit action for votes.

Eight fresh builds of the same synthetic ceramics studio app. Two independent runs per condition on each of GPT-6.3 Astra and GPT-6.2 Sol. No design companion, manual UX requirements in the brief or quality retries. The harness invoked the local automatic hook and supplied its 1,410-character response from frozen UX Instinct 2.17.70 to the assisted runs. The harness staged just the router and library in temporary folders and appended the hook response. This tests prompt routing independently of desktop skill discovery. The prompt, test cases and original outputs are preserved. Only the interactive previews simulate browser storage.

| Passed out of four builds | Control | With skill |
|---|---:|---:|
| Reopen two competing descriptions in turn after saving unchanged | 0 | 4 |
| Choose the other chat draft and send it once | 0 | 4 |
| Preserve chat and next draft after a second tab edits the description | 0 | 4 |
| Basic undo and redo during the second-tab edit | 4 | 4 |
| Switch collections offline, reopen and reconnect | 2 | 4 |
| Intentional repeat sends and two reconnects | 2 | 4 |
| Type immediately, select by keyboard and restore after reopening | 2 | 4 |

An additional check used focused select menus with Up or Down and buttons with Enter. All 24 assisted choices across description and chat at 320, 390 and 1280 px returned the exact other text. This checks activation after focus, without testing the entire Tab path. The controls offered no choice.

Three controls accepted immediate typing. Two also passed selection and reopening. All eight supported ordinary Left and Shift+Left in both editors at five widths. None of the 80 editor checks detected horizontal overflow, overlapping DOM text ranges or failed selection. These checks cannot rate aesthetics, small type or text drawn in images. Votes are separate.

The four controls retained only one conflicting version in each field. Every assisted build kept both. Both Sol builds provided buttons and both Astra builds provided select menus. The measured conflict begins with simulated input composition in one tab while a second tab saves. The composition end event is untrusted. This does not establish behavior with a real IME or a remote service.

Costs varied. Median uncached input rose from 4,317.5 to 12,171.5 tokens. Median output rose from 18,436.5 to 22,278. Assisted runs recorded nine failed command attempts in total. All eight produced usable apps. These totals include the entire agent run. They cannot isolate the cost of the hook. No monetary estimate.

For reproduction use a fresh copy. Inspect selectors.json and call measure.py with each build stem under Python with Playwright, Edge and Pillow. Existing runs are skipped. audit.py checks app hashes, setup, storage seeds, full description equality and transcript markers. Run results.py, costs.py and fit_report.py for tables. compare.py builds Review.html. Run preflight.py 390 and 1280 before serving. Original scores are separate from gallery QA.

Gallery QA passed 384 replay rows, 80 screenshot comparisons, 32 conflict scenarios, 16 live sends and both toolbar widths. Ballot submission, updates, persistence and retries passed against a disposable inbox. Run check_all.py to check the freeze and saved keyboard, conflict, replay and live results.
