# Palabra · Chapter switching

[Review](http://127.0.0.1:48731/195/Review) · [Revision](http://127.0.0.1:48731/195/Revision)

Development retest. Reuse round 193 controls and 2.17.39, generate four paired 2.17.40 builds with unchanged prompt and browser procedures. Freeze before retest. No quality retries or extra design skill. This prompt informed candidate routing so the result is not a generalization test.

Primary. Insert a draft in The Orchard, switch directly to Low Tide, enter a different draft. Undo twice and Redo twice. Verify focus, text at each step and correct drafts after return and reopen. Repeat for translation prose. Run keyboard and browser history commands separately. Check that private markers stay out of transcripts. Record modal, unavailable and unsupported controls separately. Secondary. Test immediate typing after offline Send, restart and reconnect, responsive fit, and sequential typing through empty undo history. Live A/B design votes are independent of the behavior measures.


| Scenario | Without | 2.17.39 | 2.17.40 |
|---|---:|---:|---:|
| Chat shortcuts | 0/4 | 0/4 | 3/4 |
| Translation shortcuts | 0/4 | 1/4 | 3/4 |
| Chat browser commands | 0/4 | 0/4 | 3/4 |
| Translation browser commands | 0/4 | 0/4 | 3/4 |
| All four routes twice | 0/4 | 0/4 | 3/4 |
| Drafts correct on reopen via both methods | 0/4 | 4/4 | 4/4 |
| Translations correct on reopen via both methods | 4/4 | 3/4 | 4/4 |
| Wrong chapter marker via browser Redo (lower is better) | 4/4 | 0/4 | 0/4 |
| Sequential keys through empty draft and reopen | 3/4 | 4/4 | 4/4 |
| Wrong chapter marker via sequential keys (lower is better) | 1/4 | 0/4 | 0/4 |
| Immediate typing after Send | 4/4 | 4/4 | 4/4 |
| New draft survives reconnect | 3/4 | 4/4 | 4/4 |
| First marker appears once after reconnect | 4/4 | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 3/4 | 4/4 | 4/4 |
| Entire offline cycle | 3/4 | 4/4 | 4/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 | 4/4 |

## Reading these results

Each column covers four builds of a single Spanish-to-English translation app, with two runs each of Astra 6.3 and Sol 6.2. The model prompt contains product requirements only. No design skill was layered on. Automated checks are independent of visual preference. The built-in Submit button stores your selections locally.

The primary sequence inserts one marker in the first chapter, switches to the second, inserts a different marker, uses Undo twice then Redo twice and compares both chapters after return and restart. Each row requires two passes. The first Undo should restore the baseline. An extra Undo should stay there. The first Redo should restore the edit and the second should leave it intact. The authoring field must stay focused throughout the four commands. Browser commands use Edge's debugging interface separately from shortcuts. Content recovery is scored separately to show when an extra Redo was needed.

The empty-history check types characters individually and keeps undoing until empty, then uses one more Undo. It accepts different grouping. The offline handoff test uses the visible switch and clicks Send. It immediately types a second draft without refocusing, reopens and checks the transcript after reconnecting. The extended test edits prose too, sends offline, starts a draft, moves to another chapter, writes a second draft and closes immediately. It verifies that the message appears once in the original conversation, both drafts remain private and the translation belongs only to its original chapter. These are local browser simulations. Transcript counts do not prove server delivery or exactly-once transport.

The two recorded passes and offline tasks run against the unchanged generated HTML in clean contexts. The interactive preview uses a sandbox and simulated storage, which can affect native history and focus. The size sweep detects document overflow at 57 widths. The text probe checks visible DOM text rectangles at four sizes. It does not judge typography, read every scrolled area or check every state.

Keep the neighboring research folders for the shared harness. The freeze includes prompt, package and generator hashes. Recheck with transfer.py, boundary.py, handoff.py, departure.py, layout.py and sweep.py in a clean output copy. The gallery uses compare.py. Test with panelcheck.py, check_sequence.py and ballot_test.py. The latter uses a temporary database. The original generation is guarded against accidental repetition. No reviewer ballots belong in the archive.

## Candidate retest

The same chapter brief triggered 530 characters in 2.17.39 and 1,388 in 2.17.40. The previous hint deferred to checks that could not run in the hosted sandbox. The revised hint supplied the history and offline guidance directly. This tests inline activation. It does not establish that an agent will discover the package by itself. Median output length was 14,516 tokens without guidance, 14,080 for the previous version and 19,180.5 for the revision. Small samples and variation in generated HTML make this a descriptive comparison.

Three revised apps restored the correct value on the first Redo for both fields via keyboard and browser commands in both runs. The remaining Sol build restored the correct value on the second Redo. It retained hidden textareas for other chapters in the same frame. See research-196 for a separate diagnostic. No generated file was edited to improve its score. The four unassisted apps showed the wrong draft during browser Redo. No wrong-chapter message delivery is implied.

One revised Sol preview originally called a parent function across an opaque iframe. The gallery adapter in opaque.py uses message passing instead while preserving source and frame-token checks. It affects only the preview, whose timing, IME behavior and offline transitions can differ from standalone. The first six steps of the keyboard chat trace matched the originals in the dedicated preview check for all four revised apps. Use the recordings to judge restart and reconnect. The narrow-screen review uses the chapter picker when navigation buttons are absent. The screenshots for the four revised apps showed no obvious text-on-text overlap at 390 px. Word wrapping and scroll areas remain design considerations.

The Review and Revision pages passed 2,400 recorded table row checks across 390 and 1280 px and the disposable submission suite. Use join.py only after completing the four new builds and probes. It imports the prior files under distinct arm names and validates paired prompts. The automatic analysis counts each build once, regardless of replay count. No votes were used to choose winners.
All 32 live panel traces matched the first six steps of the standalone chat test across both pages and widths.
