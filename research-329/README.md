# Offprint · queue a message and keep typing

[Interactive comparison](http://127.0.0.1:48731/329/Review). One GPT-6.2 Sol app from study 325 before and after a manual adjustment. This experiment is separate from automatic skill performance.

Turn on offline mode. Type Signal 419 in Drift chat and queue it. Start Pine 826. Switch to Quartz, return to Drift and reconnect. The original delivers the first message but leaves its text in the next draft. The revised version clears only a successfully queued revision, returns focus to the composer, and presents the queued message in the existing transcript. The same row loses its queued status on delivery.

repair.py reproduces the change and measures both versions in the native offline scenario at 390 and 1280. The revised version passed both widths and the original failed both. repeat.py checked two deliberate sends with identical text and a separate failed queue write. On a simulated storage exception the draft stayed intact for retry. At both widths two reconnects and reload preserved two deliberate sends, one successful retry and the later unsent text. This is simulated browser storage. It does not prove exactly-once delivery by a remote service.

Use gallery.py to generate the preview. verify.py --prep and verify.py exercise both sides at both widths, including immediate typing on the revised side. Fullscreen and separate tabs passed at both widths. ballot_test.py uses a disposable inbox.
