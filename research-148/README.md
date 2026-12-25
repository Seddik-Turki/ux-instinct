# UX Instinct 2.17.28 candidate

The combined prose and chat route for standalone HTML now asks the agent to type again after clicking Send, without clicking back into the editor. It cautions against taking focus away from the user. The cue keeps the existing instructions for history, newer drafts and delivery, and does not add visible interface elements. It measures 1,449 characters for Glasshouse, 39 more than the preceding version.

Studies 145 and 147 motivated the change. The repaired copies are diagnostic only. This package has no new generated-app score. No global installation changed.

Rebuild with prepare.py and build.py using the adjacent studies. Run unittest discovery under release, coverage.py and integration.py UX-Instinct-v2.17.28-candidate.zip. The final package passed all 119 unit tests, 334 archived cases, 52 routing cases and 17 disposable installation checks. A first wording failed four assertions for a missing phrase. The final cue restored that wording without relaxing existing tests.
