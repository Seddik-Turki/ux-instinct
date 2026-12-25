# Focused document updates

[Manual repair comparison](http://127.0.0.1:48731/317/Review) · [Original apps](http://127.0.0.1:48731/316/Review)

Type Lime 618 at the start of Juniper’s description, then Link tab. Return to the first document and click inside it again. Go to the linked tab, change Lime 618 to Rose 972 and save. Return to the original editor. Undo and redo, then reopen.

This is one Sol app with and without a manual adjustment to synchronization. Both sides show identical art. The original can leave the editor on Lime 618. Undo and Redo create a branch. On reopen Rose 972 was still available from the draft picker. Checking document.hasFocus alone also failed because headless Edge reported focus in both tabs.

The revised example lets a clean description adopt a direct successor during focus. The existing pending-composition and unsaved-change guards remain. It remaps selection offsets in the unchanged prefix or suffix and preserves backward selection. It does not merge arbitrary edits. The patch is scoped to this example and is separate from skill performance.

repair.py and native.py preserve the first attempt. fix.py builds and tests the revised file. safety.py verifies full conflict recovery in note and chat, plus a backward selection after an inserted prefix. gallery.py and verify.py check both sides at 390 and 1280 px. The native and linked results agreed on return, undo, redo and fresh open. Fullscreen, standalone reload and partial ballot update checks passed.
