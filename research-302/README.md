# Changing the active revision twice

[Original apps and results](../research-297/README.md) · [Candidate guidance](../research-301/README.md) · [Manual test script](proof.py)

For each of the four 2.17.69 Folio outputs, the local repair records which revision the user explicitly saved. It checks for that revision on a fresh open. The test starts with the original conflict recording, selects whichever draft is not open, saves without typing, closes and opens a new tab. It then selects the prior version, saves and opens a third tab. All eight checks matched the complete selected text. The second switch also confirms that the other draft remained available.

Run proof.py here with offline Playwright, Pillow and Edge. Each .json file records the original and repaired digests. Each .checks file records the two expected prefixes and full-text comparisons. These are manual, app-specific patches. The experiment does not measure generation using the new candidate or address every stale-tab race, deletion or storage failure. Only explicit Save clicks were exercised. The separate [interactive study](http://127.0.0.1:48731/300/Review) shows two manual repairs with a different Sol implementation.
