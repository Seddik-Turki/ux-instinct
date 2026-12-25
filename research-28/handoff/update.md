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

