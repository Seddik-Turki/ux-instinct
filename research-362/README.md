# Two-tab handoff · Errata

[Blind comparison and replay](http://127.0.0.1:48731/362/Review)

These are the eight original Errata builds from research-355. This is a new probe on those builds. Do not count these as additional generations.

Type a message. Use Link tab to open a second copy with the same draft. Send in the original tab. Edit the manuscript in the linked tab, close it, and open a fresh copy from shared storage. Replay tests shows each of these five steps. Full screen retains your active copy. New tab deliberately opens a fresh isolated copy.

On the native browser test, all four controls showed the sent draft again and lost the transcript entry after the unrelated edit. All four assisted builds still showed the message once, the empty composer, and the changed manuscript. This tests a single synthetic localStorage implementation per generation, with the network blocked. It does not verify server behavior or two simultaneous sends.

The first linked preview runs lagged behind native tabs. The parent of the secondary iframe must relay the change itself so the iframe can verify the sender. The corrected relay in the local review hub preserved the sandbox and reproduced all five observations in all eight builds. Earlier traces are retained with suffixes. No generated source or archived ballot was changed.

Run handoff.py from research-355 for the native probes. In this folder gallery.py assembled the review. linked.py checks the live secondary window. audit.py --live verifies the native and linked results, 80 replay comparisons, eight independent tabs and native fullscreen on all eight versions. Use Playwright and Pillow. Ballot tests write only to a temporary database.
