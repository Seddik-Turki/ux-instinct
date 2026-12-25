# Undo after a shared edit

[Blind comparison](http://127.0.0.1:48731/473/Review) · [Blind revision comparison](http://127.0.0.1:48731/473/Revision)

Choose Full screen A or B for the current app. New tab starts an independent copy. Link tab lets you try shared edits. Replay tests shows both paths. Submit saves votes locally.

After nudging the left door right once, open a second tab. In one path wait. In the other, press Right and then Left in the second tab, returning to the same number. Switch back to tab 1 and press Ctrl+Z. Close tab 2 first, close tab 1 and reopen. Both paths start Undo from an identical displayed angle. See protocol.md.

In all four 2.18.21 builds and all four 2.18.18 builds, Undo reversed the local step after the idle visit. After the other tab moved the door away and back, Undo left that newer choice intact. All four plain builds kept the edited value in both paths. No plain app showed the idle Undo response here. One plain app had functioning angle controls but no 3D rendering. No observed Undo changed the pose after the second tab's round trip, so no repeat criterion was triggered. The right door stayed fixed and reopening agreed with the immediate results.

This is a behavioral distinction under a local absolute-pose Undo expectation. Matching the number alone cannot prove revision tracking or a particular implementation. A shared or relative history can have different semantics. This reuses study 462 with one synthetic brief and two outputs per model per arm. No design preference is inferred.

The exploratory pilot in runs/ relied on a fixed Tab count that could miss the intended target. Exclude it. trial.py checks the control identity at runtime. Four incomplete attempts in tracked/*.issue lacked a fallback for controls identified by visible text. The fallback follows the source study’s locator. Both paths were rerun on both affected apps. evidence.py and summary.py require matched targets, trusted events, real visibility changes and both remote steps. metrics.csv reports degrees relative to the first committed value for Undo, closing and reopening. No code was changed inside the apps.

Use offline Playwright and Edge. comparison.py builds the two galleries from tracked only. steps.py and steps.py Revision check desktop and phone-width replay, desktop fullscreen and clean independent tabs. ballot_test.py uses a disposable database. verify.py checks the apps and all 288 recorded images and captions. The known history exception during separate text-entry checks is logged in app-errors.jsonl.
