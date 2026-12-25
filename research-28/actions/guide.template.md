# Short commands and the state they depend on

Open only the active section. These archived guides illustrate conventions in specific products. The tests are engineering inferences, and the product's permissions, data model and native controls take precedence.

## Schedule and find messages

[Mattermost scheduling](@175@) describes a scheduled list, rescheduling and failure when the channel no longer accepts a post. Attachment policy can differ across products. The visible schedule and the actual delivery time must agree. Keep the planned time and destination together. If only local execution is possible, represent that limitation honestly. A tab timer cannot promise delivery while the app is closed.

Schedule in one room. Type another message. Return to the scheduled item, change the time and cancel it before delivery. Check the original scheduled job and its revision, the other draft, and the correct room. In an isolated test let delivery finish during cancellation. Report the observed outcome. A pending cancellation is not proof the message was withdrawn.

[Mattermost search](@176@) supports team scope and jumping into context. Search for a phrase that appears in two rooms. Open the second result, then go back. Preserve the private query, scope, focus and scroll position in the appropriate session. If access changes before opening, do not reuse an unauthorized snippet. A search should not mark a whole thread read just because a preview loaded.

## Revisions and collaboration

[Co-editing](@73@) and the [collaboration tab](@75@) in ONLYOFFICE connect review, comments and document versions. Show only existing actions. Do not turn a collaboration request into a new permanent dashboard. Apply a local decision while a different paragraph changes elsewhere. Undo without replacing that other contribution.

[File recovery](@184@) and [sync history](@183@) in Obsidian have different purposes. When history exists, explain the scope of the snapshot and preserve the current draft through comparison and cancellation. Know which version was actually saved. Do not invent a retention window or promise a permanent backup. Reopen the recovered result from the normal entry list.

## Picking, selection and camera control

[PlayCanvas picking](@187@) and [screen-space picking](@192@) illustrate different implementations. Preserve the renderer. Test the user's result, including a small pick target after resizing, depth ordering, exclusions and parent-versus-child selection. With [tree synchronization](@36@), reveal the chosen object in the hierarchy only when linking is intended. A tree highlight should not silently change geometry.

[Box element selection](@14@) changes a selected set. [Box zoom](@39@) changes a view. [Fit all](@43@) uses visible objects. Verify that an invisible outlier cannot shrink everything else to a dot. A tiny, empty, or cancelled rectangle must leave a recoverable view. [Camera controls](@193@) can mean orbiting, flying or panning. Preserve existing mappings. A drag on the viewport must not silently become a selection on release.
