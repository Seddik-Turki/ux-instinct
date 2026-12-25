# Design and discovery review

This is the review pipeline for the [frozen pilot](../research-524/protocol.md). No new generation, user rating or pilot result is implied by these tests. There is no pilot Review.html until verified generation receipts are available. Existing [opening](http://127.0.0.1:48731/518/Review), [revision](http://127.0.0.1:48731/519/Review) and [landscape](http://127.0.0.1:48731/522/Review) reviews keep their prior workflows.

### Review sequence

1. Compare opening images. Choose a design before trying the apps. The side assignment stays stable on refresh.
2. Try the stated goal in each version. Choose Done, Stuck or Skip separately for A and B. Rate the interaction. A skip counts as missing evidence.
3. Submit at any point, including after a single design choice. Ctrl+Enter works outside the apps. Later submissions update the same ballot.
4. After every pair has first-pass responses, a deliberate action locks those responses and opens the directed checks. Mark each side separately again. No model names, conditions or shortcut hints are shown during the first pass. After completing the second pass, revealing a side locks all ratings.

The two passes ask different questions. Report their outcomes separately. They cannot be subtracted to measure learning. Each measure is a self-report. In the saved task object, first and prompted arrays are ordered A then B. The candidate field on the vote identifies which side used guidance. No content typed in an app is collected by the task panel.

### Verification

- Run prepare.py from this directory after the 16 pilot attempts. It checks receipts against the frozen matrix, verifies hook text and content digests, captures the opening sizes in offline browser frames and assembles the eight pairs. Incomplete results stop publication. Keep failed attempts in the denominator when reporting the experiment. Never silently fill missing sides or reroll them.
- smoke.py used one earlier local pair to test six captures and assembly in a temporary directory. qa.py used two earlier pairs as interface fixtures on loopback with a disposable database. It exercised 390 and 1280 px layouts, refresh, partial submission, first-pass and reveal locks, retry, CSV and legacy submission protection. See compact.log. The practice screenshots illustrate the panel, with older apps standing in for the new ones.
- compatibility.py checks prior ballot serialization, response equality, retries and stale revisions on three galleries and rejects ten invalid submissions. Version 3 is now in ../review-hub/server.py. The running service indexed 416 galleries. Windows private bytes measured 6,245,060,608 for the previous process and 21,266,432 after opening the three galleries on the replacement. This is a point-in-time comparison. Startup still parses each gallery and memory rises while rendering individual responses.
- The desktop and phone images of practice ballots are internal QA. The live pilot requires verification of the actual generated apps and their recorded states.
