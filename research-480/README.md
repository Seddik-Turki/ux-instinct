# A draft changes between press and release

[Plain vs automatic](http://127.0.0.1:48731/480/Review) · [Automatic vs extra checks](http://127.0.0.1:48731/480/Revision) · [Matched repair](http://127.0.0.1:48731/481/Review)

Use Replay tests. Compare the text under the pointer on press, after the second tab replaces it, on release and on reopening. The gallery also offers fullscreen, independent tabs, linked practice views and local submission.

These are 12 unchanged Folio builds from study 475. With the other tab idle, all 12 showed one sent copy on release. Two plain apps lost that copy on reopening. With the draft replaced, all eight assisted apps adopted the new draft and sent it on release. All eight repeated this behavior in a second context. No replacement appeared in the thread before release. The four plain apps kept the stale text on screen and sent the original on release. Two preserved that send and lost the replacement draft on reopen. Two kept the replacement draft and lost the send. None of the plain builds demonstrated correct synchronization through the full sequence.

The risk here is a click that acts on a different draft than the one under the pointer when the user pressed. This test forces a delayed release following a genuine visibility change and confirms pointerdown, pointerup and click. The browser automation deliberately sends input to two pages. It does not establish how commonly a physical gesture would do this. All messages were synthetic and stayed in offline test contexts. This study uses 2.18.24 and cannot score a newer skill.

Run trial.py, repeat.py, evidence.py and summary.py. scores.json excludes repeats and metrics.csv includes them. comparison.py builds pages once. steps.py and steps.py Revision checked replay at phone and desktop widths plus fullscreen interaction and new tabs at desktop width. verify.py checked 224 images and captions. ballot_test.py used temporary storage.
