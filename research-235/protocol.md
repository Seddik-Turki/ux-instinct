# Keyboard ownership between a scene and its title

Replay all eight original Kiln builds and all eight original Orbit Hall builds in a desktop Edge context. No generation retries or amendments. Compare two routes from a fresh page. Use inventory selection for the blue item. Use the same viewport and saved coordinates as the original group.

1. Hold Right on the item, click into the title and press Home while Right is down. A repeat should advance the caret without moving the piece. Click the item in the list before releasing Right. Deliver another repeat and release. Expect no more movement until a fresh press. Undo the fresh press, then the movement before entering the title. Redo both. Check after reload.
2. Hold Right in the title first. Move directly to the inventory and deliver a repeat before keyup. An editor must not start a scene gesture from this stale repeat. Verify a fresh Right works. Undo and redo only that movement.
3. After moving one object, type a title suffix. Undo the suffix and try Undo again with an empty text history. Neither Undo may move a piece. Redo text, refocus the inventory and check scene Undo and Redo do not modify the name.

Check the native title input type, focus, trusted repeat events and the active selection. Record movement and history separately to avoid awarding a pass for ignoring all arrow keys. Preserve all initial test failures. Movement measurements are rounded to the values visible in each app.
