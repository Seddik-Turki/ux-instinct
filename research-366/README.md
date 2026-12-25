# Send in a second tab, undo in the first

[Open the blind comparison](http://127.0.0.1:48731/366/Review). Type in both fields. Use Link tab to send from the second window. Return to the first composer and use Undo and Redo. Replay tests shows the native sequence, including reopening after typing a new draft.

This follow-up uses the same eight generated editors as research-355 and research-362. It tests the opposite direction of the handoff. There were no new model calls.

All eight initially displayed one copy in the sending tab. In all four controls the first window was already stale on return. Undo cleared the local composer and Redo restored the old draft. After entering a new draft and reopening, the new text remained but the sent entry was gone. These trials cannot tell whether Undo independently revives a retired draft because the first tab never retired it.

All four assisted builds showed one entry and an empty composer upon returning. Undo and Redo preserved this state. The new draft, sent entry and manuscript edit all survived reopening. This is a simulated local conversation with external requests blocked.

remote.py runs native tests in separate Edge contexts. remote_gallery.py builds the local review. peer_probe.py checks the linked sandbox against the native observations. audit.py --live verifies the evidence. Use Playwright and Pillow. The voting tests use temporary storage.
