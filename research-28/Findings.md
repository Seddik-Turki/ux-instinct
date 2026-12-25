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

These are single revisions of synthetic apps in a browser. Model variability, real device behavior and human preference remain open. The replay addresses an observed miss, so it is a development example. The 91-topic skill passes 35 extracted-package tests and 156 routing cases used during development. It retains the four-topic and 1,450-character limit for the checks. The 2.10.1 installer is in feedback. No installation is needed for the comparisons.
