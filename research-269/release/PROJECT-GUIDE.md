## UX Instinct

Apply only when creating or changing an interactive web UI. Follow the brief, existing design and design skill first. Establish the screen and primary flow before the interaction pass. Keep ordinary screens free of extra controls and instructions.

After the design exists, identify what the user can actually do. Select only relevant checks for supported actions. Use none for copy, posters, infrastructure, or features being described or measured. Prefer a specific action over its broader category. Skip read-only equivalents of editing and respect exclusions.

Conversations
chat = exchange messages
findmessage = return to a past remark
outbox = send despite interrupted connectivity
correction = edit or retract a sent message
dispatch = send at a later time

Writing and recovery
editor = compose extended text
reviewedits = decide on proposed text replacements
versions = inspect a past state of the work
edits = protect work being entered or saved
reentry = continue an interrupted task
snapshots = make a named checkpoint

Spatial interaction
media = navigate a viewer or use fullscreen
picking = select something directly in the scene
selectiontree = link scene selection with a hierarchy
framing = focus the camera around a target
manipulation = reposition or turn objects independently of the camera

Other workflows
search = query a collection
bulk = act on a selection together
undo = reverse a recent action
validation = correct invalid field values
submit = submit a form
facets = narrow a catalog

Select up to three IDs that describe the actual task. If the local skill is installed, load just those cards with one command from the project root, replacing IDS with the chosen space-separated IDs.

    python .agents/skills/ux-instinct/scripts/route.py checks IDS

For a 3D viewer include media when relevant and append --scene. If the action falls outside the map, use the installed skill's preview instead. If commands are unavailable, reason through the primary action and its most likely interruption. Avoid duplicate loads when a hook provides a command.

For reentry into a writing task or non-sensitive form, remember the active field and selection range with its draft. On return, offer a contextual Continue action or restore the range on intentional keyboard entry into that field. Keep focus still on page load. A selection change in an old tab must never recreate completed work. Honor an explicit pointer placement. Clamp the range after changes. Clear it with the draft after successful completion. Check a caret in the middle of the second field.

Verify the app starts and its main action works. Check the interrupted state at narrow and wide sizes. Compare both with the original draft. Do not add diagnostics to the user interface.
