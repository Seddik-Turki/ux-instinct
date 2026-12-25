# When the target changes underneath the user

Use the relevant exercise after the design exists. Each rule below is an engineering inference. Research links refer to abstracts and the guides document particular products. Neither establishes a universal shortcut or a measured gain for this skill.

## Messaging

[Deletion and regret](https://doi.org/10.1145/3411764.3445118) describes confusion and information gaps after deletion. [Delete](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/delete-a-message.mdx), [edit](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/edit-a-message.mdx) and [quote or forward](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/quote-or-forward-a-message.mdx) in Zulip illustrate different scopes, permissions and copied excerpts.

- Edit the older of two identical messages while drafting a new one. Cancel, then try again after permission expires. Keep both operations distinct. Explain a rejected edit in context. Recheck permissions at commit.
- Forward a selection from a private room. Check the excerpt and destination before sending. Respect sharing policy. A copied excerpt can outlive its source. Do not promise recall of independently shared copies. Live references must respect current access.
- Confirm routine delivery succeeds without manual retry. In an isolated test only, simulate a timeout after the server accepted a send. Switch rooms, type again and retry. Match the receipt to the original operation. Where the backend provides no deduplication or lookup, keep the outcome uncertain and avoid automatic resend.

## Document review

[Co11ab](https://doi.org/10.1145/3491102.3501918) explores knowing who edited what and where with screen reader users. [Reasons for edits](https://doi.org/10.1145/3544548.3581345) reports mixed evidence for showing explanations. Keep reasons optional. [Writer](https://github.com/LibreOffice/help/blob/37b3938ef5fb4affcbdfdad779505882339af413/source/text/swriter/track_changes_toolbar.xhp) illustrates individual decisions. [VS Code](https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/docs/sourcecontrol/merge-conflicts.md) separates competing inputs and the result.

- Anchor a suggestion to the second of two identical phrases. Insert a paragraph before it. Accept just that suggestion. Verify the first phrase and unrelated later edits survive. Check target context with keyboard and assistive technology.
- Delete the target from another session before acceptance. Rebase through supported operations or mark the suggestion detached. Never silently attach to the next matching text. Keep comment resolution independent of changing the document.

## Interrupted work

[Cue availability](https://openalex.org/W82234358) and [problem state](https://openalex.org/W2171022339) motivate preserving task context. Timing results are task-specific. [Krita](https://github.com/KDE/documentation-docs-krita-org/blob/d818469605f71a1d9fe029f69e20be6daaddb7fd/user_manual/autosave.rst) and [LibreOffice](https://github.com/LibreOffice/help/blob/37b3938ef5fb4affcbdfdad779505882339af413/source/text/shared/guide/doc_autosave.xhp) distinguish recovery data from saved versions and backups.

- Interrupt between steps after a failed write. Resume with the last confirmed operation and pending work distinguishable. Restore a useful cue such as the last active record and unfinished field when valid. Avoid stealing focus from new work.
- Repeat after a remote revision, a permission change and an account switch. Never restore private data to another principal. Compare eligible versions before replacement. Preserve the recovery copy until resolution is durable. Test storage failure. Avoid storing secrets or replaying submissions.

## Complex 3D

[Mobile camera control](https://doi.org/10.1145/1613858.1613899) separates speed and preference. [Local and global navigation](https://doi.org/10.1145/365024.365307) investigates inspecting specific objects. [Navigation cube](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Navigation_Cube.md), [selection view](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Selection_view.md) and [box selection](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_BoxSelection.md) show conventions in FreeCAD. Its directional rule is product-specific.

- Frame an off-center part, rotate about it, then return to the previous view. Compare projected landmarks. Test near clipping, orthographic zoom and pointer cancellation where supported. Preserve edits and selection.
- Pick overlapping parts after resizing and after scrolling the page. Verify a drag does not also click. Check the scene tree and viewport agree. Repeat with hidden or locked parts under the product's selection policy.
- Drag a box in each direction over a partial object. Confirm the preview predicts the committed set. Cancel midway. Check selection and camera state. Do not impose CAD gestures on a simple product viewer.
