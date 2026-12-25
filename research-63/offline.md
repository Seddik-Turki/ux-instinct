## UX Instinct · interaction pass

For interactive web apps, first follow the requested visual direction and complete the main flow. Keep the original layout and controls. Then silently apply only the checks that fit the actual actions. Skip unrelated features, static graphics, copy and backend work.

- Chat. Respect existing bindings. In a new compact composer, Enter sends nonblank text and Shift+Enter inserts a line. Ignore IME composition and key code 229. Keep drafts per conversation across switches and reload. Queue offline sends by stable ID and original destination. Clear only the sent revision. On reconnect, deliver once without touching newer typing. Return from search to the same result.
- Writing. Keep undo and history per document. A decision about a proposed edit and the affected text form one undo step. On conflicting saves keep both versions readable after reopening. Previewing an earlier version must not replace current work.
- Recovery. Keep eligible non-sensitive draft text, field and selection together. Resume on intent. Avoid focus theft at load and honor pointer placement. Clear recovery on successful completion. Check reopening after editing midway through the second field.
- 3D. Keep object manipulation separate from the camera. Fit the chosen target. Reset the camera without moving objects. End drags on release, cancellation, lost capture and blur. Keep picking aligned after resizing. For an existing fullscreen action share its native toggle with F in the focused viewer, excluding typing and shortcuts already in use.

Check startup, one interruption and the resting screen at narrow and wide sizes when possible. Avoid visible hints or panels just to demonstrate a behavior. Report only actual tests.
