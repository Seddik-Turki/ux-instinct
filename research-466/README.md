# Wheel modifiers and interruption

[Plain vs 2.18.21](http://127.0.0.1:48731/466/Review) · [2.18.18 vs 2.18.21](http://127.0.0.1:48731/466/Revision)

See protocol.md for study scope. Of the four original 2.18.21 builds, all four consumed ordinary wheel input after clicking the lens. Three allowed the browser default on Ctrl+wheel. The fourth prevented it. The three working plain renderers consumed both events. One prior renderer consumed both and three consumed neither. This measures desktop Edge event handling. No real browser magnification, trackpad or Mac testing is implied.

During a drag, 11 of 12 builds had a matched initial movement. The failed renderer is excluded from matched comparisons and its inactive captures remain visible. A 49 px page movement in one 2.18.21 build caused a 41° jump and a 60 px movement in one 2.18.18 build caused a 68° jump. Both recovered on Escape and late release. Study 467 isolates the translation correction on the former. No original scores changed.

Use evidence.py, modifier.py, metrics.py and summary.py with the trial data. summary.csv excludes unmatched inert movement from clean cancellation. The live galleries support blind voting, replay, native fullscreen and independent tabs. The earlier editor exception is logged separately in app-errors.jsonl.

A black band appeared in the first capture of one four-step ordinary wheel sequence. recapture.py repeated that sequence on the unchanged source and verified identical events, page state and angles. The initial capture and page remain in capture-artifacts/initial. The byte replacement in correct_capture.py stopped because identical images were present more than once. reconcile.py updates only the four specific sample keys from the rechecked sequence. The gallery study ID, apps, pair order and labels were preserved. Reload the revision page if an older copy is still open.
