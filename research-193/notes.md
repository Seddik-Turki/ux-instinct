## Reading these results

Each column covers four builds of a single Spanish-to-English translation app, with two runs each of Astra 6.3 and Sol 6.2. The model prompt contains product requirements only. No design skill was layered on. Automated checks are independent of visual preference. The built-in Submit button stores your selections locally.

The primary sequence inserts one marker in the first chapter, switches to the second, inserts a different marker, uses Undo twice then Redo twice and compares both chapters after return and restart. Each row requires two passes. The first Undo should restore the baseline. An extra Undo should stay there. The first Redo should restore the edit and the second should leave it intact. The authoring field must stay focused throughout the four commands. Browser commands use Edge's debugging interface separately from shortcuts. Content recovery is scored separately to show when an extra Redo was needed.

The empty-history check types characters individually and keeps undoing until empty, then uses one more Undo. It accepts different grouping. The offline handoff test uses the visible switch and clicks Send. It immediately types a second draft without refocusing, reopens and checks the transcript after reconnecting. The extended test edits prose too, sends offline, starts a draft, moves to another chapter, writes a second draft and closes immediately. It verifies that the message appears once in the original conversation, both drafts remain private and the translation belongs only to its original chapter. These are local browser simulations. Transcript counts do not prove server delivery or exactly-once transport.

The two recorded passes and offline tasks run against the unchanged generated HTML in clean contexts. The interactive preview uses a sandbox and simulated storage, which can affect native history and focus. The size sweep detects document overflow at 57 widths. The text probe checks visible DOM text rectangles at four sizes. It does not judge typography, read every scrolled area or check every state.

Keep the neighboring research folders for the shared harness. The freeze includes prompt, package and generator hashes. Recheck with transfer.py, boundary.py, handoff.py, departure.py, layout.py and sweep.py in a clean output copy. The gallery uses compare.py. Test with panelcheck.py, check_sequence.py and ballot_test.py. The latter uses a temporary database. The original generation is guarded against accidental repetition. No reviewer ballots belong in the archive.

## Round 193

All four 2.17.39 builds received the same 530-character inline hook output. It referred to chat and edits through a follow-up command. The four agents attempted to load the checks and the hosted commands failed. These apps therefore measure the fallback under those conditions. Do not generalize this to agents where local commands work.

All four controls displayed the wrong chapter's marker in Low Tide during browser Redo. The four assisted builds avoided that particular problem and restored both drafts after reopening. All eight missed the strict history sequence in at least one path. Restoring the right content on a second Redo is partial recovery. The first assisted Astra build also lost the second translation edit after browser commands. One control lost both unsent drafts in the combined offline check. No excess width or DOM text collisions were flagged.

The local gallery passed 1,200 replay table checks and both Submit and retry in a disposable database. The live six-step chat traces matched all 16 standalone cases at desktop and phone widths after the harness learned to open one mobile drawer. Secret model assignments and human votes are not part of the automatic score.
