# A sent draft returns on Redo

[Linked A/B](http://127.0.0.1:48731/322/Review). Both versions use the same GPT-6.2 Sol output from round 319. One has a manual fix. This is separate from the skill benchmark.

Enter Lime 618 in chat, wait a second, click Link tab and send there. Return and click in the empty original composer. Undo and Redo. Reopen. The original yielded two concatenated copies in the draft at both widths. The transcript had just one message. Full screen preserves the session. The arrow opens a fresh app.

The original replaced the textarea for a local send but assigned a value on a remote update. A first attempt gated on the reset marker passed once at 1280 and failed at 390. A queued send can eliminate the only draft before the clear marker is visible. See reset-only. The revised handler replaces and rebinds the textarea for any different value adopted in clean chat, retaining focus when active. The composition and unsaved-change guards remain. This also starts a new undo history on deliberate switches between draft versions.

The revised app kept chat empty through Undo, Redo and a fresh tab at both widths. stress.py also checked direct typing with no refocus and repeated Undo/Redo by keys and Edge editing commands, 4/4. The linked simulation matched the native observations at 390 and 1280. Fullscreen, separate tabs and disposable ballot tests passed. Edge on Windows only. The widths simulate layout, not mobile operating systems.

Run repair.py to create updated.html and measure the repair. Original native results are retained in show1-sol-nudge.*.json. gallery.py builds the comparison. verify.py --prep and verify.py exercise the local and served versions.
