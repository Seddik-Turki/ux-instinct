# Switch and return

Start in [Review-lab.html](Review-lab.html). Try the [timing and selection comparison](handoff/Replay.html) before reading the results. The Hold button introduces a delay in the harness for one side. Release it to finish. The hold works while that comparison stays open. Browser prompts are unavailable in these frames. Data and votes are temporary.

## Messenger

The [three updated pairs](labels/Model-AB.html) reuse the earlier controls. They compare those with new Sol and Astra revisions using the 2.10.5 checks. The separate Switch and return test compares skill versions on the same drafts.

- The [2.10.5 send tests](labels/queue-return.json) preserved newer text, but switching rooms before acknowledgement left the original sent text in the first composer. If a new draft in the same room happened to be identical to the sent message, that [new draft disappeared](handoff/previous-identical.json).
- In 2.10.6 the original composer cleared after switching rooms, and [intentionally repeated text](handoff/identical.json) survived in the current tab. The [newer draft](handoff/queue-return.json) also survived within that session. This version stored drafts only in memory. Reopening lost unsent text. It needs further testing on apps that explicitly support persistent drafts.
- [2.10.5](labels/cue-overlap.json) and [2.10.6](handoff/cue-overlap.json) retained the scheduled and immediate messages in the forced overlap case. [Sending from another tab](handoff/rerun.json) kept scheduled messages intact and canceled messages absent. Each sequence ran at 390 and 1280 pixels with synthetic data. No real traffic or background delivery was involved.

## Viewer

The [first 2.10.6 output](handoff/screen.json) was incomplete and failed to render. A single same-input retry produced a working scene and is the one in the comparison. Treat that as one failed and one working output. The gallery now checks a drawn canvas and five object controls. The [geometry test](handoff/museum-partial-results.json) also exercised real touch selection, resizing, hiding, orbit, fitting and recovery from an empty scene.

The [2.10.5 screenshot](handoff/selected-labels.png) shows a faint tint. The [2.10.6 retry](handoff/selected-handoff.png) is easier to locate but visibly outlines internal faces of the vessel. The [three camera positions](handoff/orbit.json) show a selection change, without establishing preference or proving a clean contour. Compare the [manual alternative](actions/Selection.html) separately.

[Resting pixel changes](handoff/drift.json) were smaller than the original control in three of four comparisons. On desktop, the new chat changed 2.965% of pixels versus 2.491% for the control. Different renders and one retry limit generalization.

The latest local candidate passed 43 package tests plus 156 development routing cases. It has 91 topics. Version 2.10.6 changes messaging and selection guidance. The newest editor evidence is for 2.10.5. Earlier findings follow in chronological groups and describe the evidence available at that stage.


# Recovery and concurrent writes

Open [Index.html](Index.html) and vote before reading the results. The two new Proof pages compare the same original Sol control to fresh revisions of its draft. These are regression checks on a known example. They should not be counted as independent apps or votes. The review pages simulate temporary per-frame storage and a queue for exclusive access. The overlapping-write tests run separately with actual browser storage and locks on a locally intercepted test origin.

## What the stress test changed

The test opened two different notes, edited each and reopened both in a new page. In the overlapping case it triggered the companion edit immediately before the first storage write. This makes a particular timing reproducible. It does not estimate how often users experience it. The browser ran at 390 and 1280 pixels wide.

- [2.10](saves/interleave.json) kept both separate notes in the sequential case but lost one during the forced overlap. The same timing also exposed a remaining race in 2.10.2 chat. The earlier chat fix covers sequential stale tabs. A new chat generation with locks has yet to be verified.
- [2.10.3](writes/proof-overlap.json) kept both notes but performed 272–362 writes during a 400 ms idle sample. Each remote change provoked a save. That generated editor is excluded here.
- [2.10.4](idle/proof-overlap.json) kept both notes open in the correct tabs, reopened both, and made zero writes during the same idle sample in all four cases. [Rapid input](idle/burst.json) and [mid-sentence typing](idle/caret.json) passed. In [separate sequential checks](idle/collision.json), four same-note cases retained only the latest text in the list after the other tab refreshed. That test alone cannot establish a conflict. In the two same-note tests with pending unsaved work, both edits survived.
- After [snapshot recovery in 2.10.4](idle/reopen.json), both texts survived, but the two visible list labels were identical. Choosing the first row after returning opened the original. This motivated a check for visible identity even when timestamps match.


- [2.10.5](labels/proof-overlap.json) again kept both notes open and saved, with zero idle writes in every sample. The [recovery check](labels/reopen.json) found the original and restored text after switching notebooks. [Restoring the same revision twice](labels/double.json) yielded three distinct list labels with no measured clipping at either width. The generated app appended a short random identifier to the revision label. That distinguishes copies but may be difficult to remember. The original still opens first when returning to the notebook. In the JSON, copy_mode only checks for the word copy in the title. The separate label and content checks establish what actually happened.

## Scope

The local 2.10.5 candidate has 91 topics, a four-topic limit, 41 passing package tests and 156 passing development checks. It is not installed. The scripted selector runs after the design pass. The replay pages use the original control and unedited revisions with temporary storage. All tests used fictional content. Success on the same draft cannot predict human preference or independent client activation. Earlier results below are retained by version.

# Two-tab exercises

Try [Cue](saves/Cue-tabs.html) and [Proof](saves/Proof-tabs.html) before reading. Both exercises use the original generated code inside isolated browser frames. The surrounding page simulates shared storage and displays committed data. Wait for that list to update before moving to the other tab. Reloading clears the exercise. The Cue replay covers scheduling, sending and cancellation. Its sandbox blocks native prompts, so rescheduling is outside the exercise.

## Observed results

In [Proof](saves/collision.json) we opened two browser tabs and verified the text by navigating the notebook list in a third. The 2.10 revision retained both edits in 12 of 12 cases. The control retained the last edit alone in all 12. The cases cross two widths, same or different notes and three starting conditions. Those conditions were fresh storage, an existing save and an existing save followed by a simulated failed write in the second tab. The last condition restored storage before the next edit.

In [Cue](saves/rooms.json) both original revisions lost a newly scheduled post or brought back a canceled one when an older tab sent elsewhere. The [2.10.2 replay](saves/rerun.json) passed both sequences at both widths. Its revision of the same Sol draft reads the latest state before applying each change. Tests used sequential writes. Truly simultaneous writes can still collide.

[Rescheduling](saves/native.json) used a real browser prompt outside the frames. At both widths the job waited through its original due time and delivered once at the new time. In a separate test we simulated delivery while the prompt was open by advancing the app clock in a test replacement for the prompt. The app refused to update the missing job, preserved the other draft and delivered only once. The generic warning did not explain whether the job was delivered or canceled. The older composer-based test was invalid for this output and is excluded.

These are repeatable checks on single generated pairs. They do not estimate success rates across unrelated applications. Both exercises reuse previous drafts. The 2.10.2 candidate passed 37 clean-package tests and 156 development routing checks. It was packaged locally and has not been installed.

# UX Instinct review desk

Open [Review-desk.html](Review-desk.html) after extracting the archive. Use fictional data. Save votes before leaving each exercise. The pages work offline in Edge. All app data is temporary.

## New generated pairs

Each comparison uses a common generated draft, the same model and identical visual direction. The control received a general request to improve behavior. The other revision received the same request plus automatically selected checks after the draft. The harness isolates storage and disables networking. This tests a scripted selector and revision workflow. It cannot establish how often a particular agent client discovers a skill by itself.

- **Cue, Sol.** The control let a draft follow the user into another room. The assisted revision isolated drafts, opened the correct message despite duplicate text and returned to the previous scroll offset and search focus. A scheduled edit that ran past delivery preserved the new text and left just one original. The late-edit and longer scroll tests ran on the assisted output only.
- **Proof, Sol.** Both revisions restored the previewed text without affecting a different note with the same title. The assisted version offered an explicit preview exit and restored into a separate copy. The extra copy can also add clutter.
- **Cutaway, Astra.** After hiding everything except the blue vessel, Fit All increased the projected blue area roughly 23 times on phone and nine times on desktop with 2.10. The control barely changed it. Neither revision visibly marked a part in the viewport when selected from the tree.

Each 2.10 assisted revision changed a smaller share of resting pixels than its control on both screen sizes. The Cue desktop difference was only 0.029 percentage points. Pixel change measures preservation, not taste or usability. See [drift](actions/drift.json) and [earlier trial findings](focus/REPORT.md).

## The viewer replay

The same Astra draft was revised again using 2.10.1. The [generated replay](feedback/Replay.html) compares two skill versions. The [manual experiment](actions/Selection.html) compares the 2.10 generated viewer to a hand-coded contour. Neither adds an independent skill-versus-control pair.

The 2.10.1 revision changed pixels inside each of three selected objects’ bounds when activated by touch at 390 px or Enter at 1280 px. Focus stayed on the correct button. Resizing, picking, dragging and empty-scene recovery passed in this example. The mesh edges were subtle on Folded peak and conspicuous on Spindle. Compare the [peak](feedback/mark-2.png) and [vessel](feedback/mark-3.png). The manual prototype marks only the silhouette and preserves the initial canvas. Its contour followed rotation and cleared on hide in the automated test.

These are single revisions of synthetic apps in a browser. Model variability, real device behavior and human preference remain open. The replay addresses an observed miss, so it is a development example. The 91-topic skill passes 35 extracted-package tests and 156 routing cases used during development. It retains the four-topic and 1,450-character limit for the checks. The latest candidate is in saves. No installation is needed for the comparisons.
