# Inspect a shared editor without changing Undo focus

When one writing surface is reused between fields, a hidden field can be indistinguishable from an empty field in a replay. Switching tabs to inspect it during the sequence also changes focus. This follow-up uses independent runs for each stopping point. The original scores and galleries are preserved.

stops.py reuses the earlier browser procedure until Undo typing, Undo restore, Redo restore or Redo typing, then stops and opens each individual field. It captures the proposal, notes and draft only after the last requested keypress. verify.py checks visible-state agreement with the original trace through the stop, matches the output hash, verifies visible capture bytes and compares both documents, the draft, sent count and angles. Each stop is a different session. These trials verify repeatable outcomes across sessions, without proving simultaneous hidden values in the original run.

For show1-sol-nudge from 442 and 449, all eight follow-up sessions matched the expected proposal and notes. The draft remained Review 94., the sent message count remained one and the angles stayed unchanged. The original undetermined edition-cycle results can be reported alongside these supplemental observations.

Run stops.py with the study number and build stem in the offline Playwright environment, then verify.py. See verified.json and the per-study subdirectories for screenshots.

Four additional stops for show2-astra-nudge from 449 also passed. All 12 sessions now agree on both documents, draft, sent count and angles.
