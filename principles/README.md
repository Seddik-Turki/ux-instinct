# UX Instinct v2.2 candidate

[Package](UX-Instinct-v2.2-candidate.zip) · [Installation](release/INSTALL.md) · [Visual review and test cases](release/ux-instinct/references/workflows.md)

The strongest recurring lesson is to put the consequence of a choice where people make it. Change the input and check that every representation of the result stays consistent.

| Tutorial frame | Candidate behavior |
| --- | --- |
| [Gmail sent notice](https://www.youtube.com/watch?v=tFfQAPDGmok&t=580s) | Pair delivery status with a working recovery or view action. |
| [Reservation map](https://www.youtube.com/watch?v=2TlIg3VokY8&t=67s) | Keep dates, availability and map consistent. In onboarding, preserve work through sign-in. |
| [Strava segment](https://www.youtube.com/watch?v=LXX_qOA5D8E&t=180s) | Make comparison groups explicit and measure real goal progress. |
| [Weight presets](https://www.youtube.com/watch?v=GGg61sdEjeI&t=765s) | Keep quantity, action subtotal and cart in sync. |

Sampled frames from all four informed the review. The linked guide separates visible examples from proposed stress tests. No media is redistributed.

## Verification

From this directory run `python build.py`, `python release/test_router.py` and `python verify.py` with the sibling instinct2 baseline available. The last command compares topic selections and rebuilds and verifies the ZIP.

All 11 tests passed. All 51 previous topic prompts retained identical selections. Of four previous app briefs, only shop changed. It added purchase alongside undo and checkout. The router still caps advice at four topics and 1,450 characters. No hosted app generations or human votes were collected for this candidate.
