# Save independent changes in two tabs

[Interactive repair](http://127.0.0.1:48731/266/Review) · [Original benchmark](http://127.0.0.1:48731/265/Review)

Type Signal 419 in Chat. Open the notes tab. Switch back to Chat, send the message and start Pine 826. Return to Notes, edit the document, and choose Reopen on that side. Compare the message list, the new draft and the saved notes. Repeat on the other side. Restart pair clears both previews.

This local variant changes the save routine in a single Nightjar control. Its original code saves a whole snapshot when the document changes and again on page exit. A tab with stale chat data can replace an entire transcript. The adjusted routine compares each tab's local changes to its own previous snapshot, reads current storage and merges independent fields. A clean tab skips the write. It never replaces the active text editor just because another tab changed.

In fresh Edge contexts the original failed and the adjusted version passed all six checks. They cover queued and online sending before a notes save, deletion and replacement of a stale draft, and document editing after visiting an idle or active chat tab. The live comparison uses two isolated sandbox frames for each version. A local message bridge transfers their in-memory storage and simulates closing the writer first. The recorded results use actual same-origin tabs. These tests cover sequential saves to separate fields. A background tab may still show stale data before reopening. Collections are whole fields. Simultaneous writes are not serialized. Conflicts use the app's existing storage warning and do not have a conflict resolver. This is a demonstration, not a production storage layer.

Run build.py, tests.py, gallery.py and compare.py. check_sequence.py verified 152 rows. live.py reproduced both outcomes on desktop online and phone offline, including the notes and isolated drafts. ballot_test.py checked submission outside the live database. No skill scores are changed.
