# Edge cases from interactive trials

Use the section for the active task only. These are implementation hypotheses informed by abstracts and a small model pilot. They do not establish user preference. Reuse existing controls. Keep fault injection in tests.

## Restore the whole decision

[Undo policies in group editors](https://doi.org/10.1145/358916.358990) separates which operation to undo from the mechanism used. A local generated editor could reverse accepted wording but left the proposal closed. When decisions are reversible, include the decision, anchor and text in one history operation appropriate to the editor. Preserve the native text editing history and input method. Do not intercept all shortcuts globally. With shared history, respect intervening edits and the product's author and permission rules.

Insert a duplicate phrase earlier in the same paragraph, accept the later one, undo once and redo once. Check the proposal, text, selection, focus and other edits at each step. A product that deliberately separates review from text history needs a clear reversal policy.

## Give recovery a working exit

[Conflict resolution alternatives](https://doi.org/10.1145/2145204.2145413) discusses competing edits and choice of policy in collaborative editing. In the pilot, stale application lists erased a different entry's new value. Another version protected the saved revision but told users to save a separate draft without providing that action.

1. Open two tabs. Change different records and save both. Re-read both from storage. Avoid replacing a collection from stale memory. Use atomic updates or conditional writes when available.
2. Repeat on the same record. Protect the newer state and the unsaved local work. Follow the offered recovery action through completion. A copy needs a fresh ID and a discoverable entry. Cancel should retain work. Do not imply that a local copy can be stored if storage is full.
3. While the conflict is visible, actually click the primary control. Passive notices must not intercept pointer events. Interactive notices need reachable actions and placement clear of other controls. Keep errors requiring action available until resolved. Test at short heights with the keyboard open.

## Orientation during inspection

[Minimal landmarks in a desktop environment](https://programs.sigchi.org/chi/2026/my-schedule/content/222514) reports improved orientation when a persistent landmark breaks symmetry. [Precise orientation tasks](https://doi.org/10.1145/985692.985702) found advantages for combined 2D and 3D views in certain tasks. A keyboard switch is different from a navigation environment. Start with existing, recognizable geometry and selection cues. Avoid adding a compass to every product viewer.

Frame an off-center part, rotate it into a confusing angle and return. Check which object is selected, its position on screen and its visible relationship to the assembly. Check camera reset separately from selection clearing. If overview explicitly means deselect, honor that policy. For precision tasks, verify known front and top views against asymmetric landmarks. Retest after resizing and after a second touch ends.
