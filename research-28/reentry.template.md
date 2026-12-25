# When the target changes underneath the user

Use the relevant exercise after the design exists. Each rule below is an engineering inference. Research links refer to abstracts and the guides document particular products. Neither establishes a universal shortcut or a measured gain for this skill.

## Messaging

[Deletion and regret](@0@) describes confusion and information gaps after deletion. [Delete](@7@), [edit](@8@) and [quote or forward](@9@) in Zulip illustrate different scopes, permissions and copied excerpts.

- Edit the older of two identical messages while drafting a new one. Cancel, then try again after permission expires. Keep both operations distinct. Explain a rejected edit in context. Recheck permissions at commit.
- Forward a selection from a private room. Check the excerpt and destination before sending. Respect sharing policy. A copied excerpt can outlive its source. Do not promise recall of independently shared copies. Live references must respect current access.
- Simulate a timeout after the server accepted a send. Switch rooms, type again and retry. Match the receipt to the original operation. Where the backend provides no deduplication or lookup, keep the outcome uncertain and avoid automatic resend.

## Document review

[Co11ab](@1@) explores knowing who edited what and where with screen reader users. [Reasons for edits](@2@) reports mixed evidence for showing explanations. Keep reasons optional. [Writer](@10@) illustrates individual decisions. [VS Code](@11@) separates competing inputs and the result.

- Anchor a suggestion to the second of two identical phrases. Insert a paragraph before it. Accept just that suggestion. Verify the first phrase and unrelated later edits survive. Check target context with keyboard and assistive technology.
- Delete the target from another session before acceptance. Rebase through supported operations or mark the suggestion detached. Never silently attach to the next matching text. Keep comment resolution independent of changing the document.

## Interrupted work

[Cue availability](@3@) and [problem state](@4@) motivate preserving task context. Timing results are task-specific. [Krita](@12@) and [LibreOffice](@13@) distinguish recovery data from saved versions and backups.

- Interrupt between steps after a failed write. Resume with the last confirmed operation and pending work distinguishable. Restore a useful cue such as the last active record and unfinished field when valid. Avoid stealing focus from new work.
- Repeat after a remote revision, a permission change and an account switch. Never restore private data to another principal. Compare eligible versions before replacement. Preserve the recovery copy until resolution is durable. Test storage failure. Avoid storing secrets or replaying submissions.

## Complex 3D

[Mobile camera control](@5@) separates speed and preference. [Local and global navigation](@6@) investigates inspecting specific objects. [Navigation cube](@14@), [selection view](@15@) and [box selection](@16@) show conventions in FreeCAD. Its directional rule is product-specific.

- Frame an off-center part, rotate about it, then return to the previous view. Compare projected landmarks. Test near clipping, orthographic zoom and pointer cancellation where supported. Preserve edits and selection.
- Pick overlapping parts after resizing and after scrolling the page. Verify a drag does not also click. Check the scene tree and viewport agree. Repeat with hidden or locked parts under the product's selection policy.
- Drag a box in each direction over a partial object. Confirm the preview predicts the committed set. Cancel midway. Check selection and camera state. Do not impose CAD gestures on a simple product viewer.
