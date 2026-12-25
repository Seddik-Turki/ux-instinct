# UX Instinct · 2.14.1 routing experiment

Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.

Start with the visual design and primary flow. Then add behavior to the controls already on the screen. Keep design decisions with the app and its design skill.

## Try it

Use the [installation guide](INSTALL.md) to choose the portable skill or the project hook. You can inspect the local router before installing anything. From this extracted folder in PowerShell, run

    'Build a team messenger with replies and an outbox.' | python package/route.py preview

The JSON contains selected topic IDs and the short interaction pass. For an example involving a visual application, try

    'Build an interactive 3D viewer with a scene hierarchy, visibility controls, orbit, fit to view and fullscreen.' | python package/route.py preview

The router reads English feature descriptions. It can route up to four topics from a catalog of 91 with at most 1,450 characters of advice. Language matching can miss indirect requests or select irrelevant checks. The agent still needs to inspect the product.

## What to verify

- In a messenger, confirm that resizing cannot silently turn the newline key into Send. Test a quote across a room switch and queue a message before another tab writes a draft.
- In an editor, accept a change to the second of two matching phrases. Undo and redo both the decision and its text. When a competing save creates a second version, read it from the interface and verify the main document is unchanged.
- In a viewer, select visible geometry after resizing. Interrupt a touch drag, move an unpressed pointer and verify the camera stays still. Use the focused viewer's existing native fullscreen action when adding a shortcut. Preserve any established meaning for the same key.
- On every screen, check startup and the primary task, then compare the resting design at equal widths.

## Evidence and limits

The unit tests exercise routing and package behavior. A separate local smoke test also checked a disposable project with another hook, repeat installation, removal, and parity between the hook and portable advice. No real account data or saved messages are required. The package does not contain browser trial data.

The earlier blind app trials used earlier frozen packages. They motivated this candidate. Their scores cannot be attributed to it. A new end-to-end trial is needed before claiming a reliable design or behavior improvement. See [sources](SOURCES.md) for design precedents and [the skill](ux-instinct/SKILL.md) for its operating guidance.

## English routing preview

This preview keeps the 2.13.8 behavior cards. It recognizes more ways of describing private conversations, delayed delivery, proposed wording, ongoing saves and parts in a 3D scene. The router separates descriptions of a product on its marketing page from actionable features on that page.

Try these requests with the preview command.

- Add DMs to the club roster.
- Make a proofreading desk for a publisher with accept and reject buttons on each proposed change.
- Build a 3D instrument explorer with a tree of components.

Inspect the selected topics and skip anything the product does not support. Router tests measure which advice is selected. They cannot establish that the host invokes the skill, that generated code works or that a design is preferred.

## Testing similar requests

This experimental router also checks incomplete answers, changes to the orientation of scene objects, and searches across chat channels. These examples exercise the boundaries of the English router.

- Orbiting the camera around fixed objects should not add object editing.
- A dashboard reporting how many visitors abandoned a form should not get advice to save drafts.
- Finding rooms by name is different from locating a message within them.

The experiment retains the previous design guidance and behavior cards. Round 58 generated the apps using the earlier 2.14.0 preview. This archive has only been evaluated for routing, installation and command behavior.
