# Browser feedback · Folio

Open [Review.html](Review.html) to compare four starting states. Open [Conflict.html](Conflict.html) to compare recoveries in both typing orders. These are the same eight revisions used in Round 54 with one startup correction, so prior exposure can affect blinding. Both sides had the same correction allowance. Export each ballot before opening the labels. The [local ballot reader](Ballots.html) accepts the original CSV filenames.

## After voting

| Folio task | General | 2.13.8 | 2.13.9 first output | 2.13.9 with startup check |
|---|---:|---:|---:|---:|
| Accept a revision, undo and redo | 0/4 | 4/4 | 3/4 | 4/4 |
| Recover from a failed save | 4/4 | 4/4 | 3/4 | 4/4 |
| Recover competing versions | 0/4 | 3/4 | 3/4 | 4/4 |
| Total | 4/12 | 11/12 | 9/12 | 12/12 |

The local runner opened each of 28 distinct generated HTML files at 390 and 1280 pixels. Four general revisions appear in both studies and were checked once by content hash. One file threw an uncaught syntax error at both widths. It still rendered static text. The other 27 received no repair request.

A fresh session using the same model received the failing synthetic HTML and Edge error locations. No earlier diagnosis, manual correction, arm label or grading tasks were supplied. It returned one exact replacement that inserted a closing brace. The output matched the independently corrected file in Round 55 byte for byte. The repair call used 23,039 input tokens including 16,896 cached and 109 output tokens.

Both widths then passed startup, immediate review history and failed-write recovery. Both competing input orders preserved the two texts without changing the main translation on inspection. Only the changed output needed new behavioral checks. The unchanged observations come from Round 54. The comparison used the app's copy list when available.

This is one successful repair of a known failure. It cannot estimate the repair rate on new apps. The runner triggered the check automatically, so these results do not measure whether an agent chooses to verify its own work. No design votes are inferred. Keep the first-output scores separate.

## Evidence

See [protocol.md](protocol.md), [audit.json](audit.json), [scores.csv](scores.csv) and [the changed editor's observations](folio-sol-r2-skill-actions.json). In the local research workspace, delivery.py rebuilds the galleries from the original Round 54 files and retained model response. It makes no inference calls. The startup generation script is separate. The portable kit includes the isolated galleries and recorded measurements.
