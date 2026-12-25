# Two-tab edits · order sensitivity

[Compare with unassisted builds](http://127.0.0.1:48731/285/Review) · [Compare earlier and revised guidance](http://127.0.0.1:48731/285/Revision) · [48 recorded combinations](matrix.csv)

Open the task after judging design. Change Edited first and Closed first. The table shows the state of the visitor briefing, sent message and draft on reopening. The second table is a separate immediate-typing test from 281. With focus on the Both, A or B button, press Left for A, Right for B and Home for both. Keyboard events inside the demos stay there.

These are the twelve original Tideline builds from 278 and 280. The control comparison uses the same pairs as 280. Count repeat reviews separately. The revision comparison directly pairs the 2.17.64 and 2.17.65 outputs by model and run. A reviewer familiar with a prior page may recognize the builds. Submit stores local votes for each gallery separately.

| Edited first | Closed first | Control | 2.17.64 | 2.17.65 |
|---|---|---:|---:|---:|
| Chat | Chat | 0/4 | 4/4 | 4/4 |
| Chat | Briefing | 0/4 | 4/4 | 4/4 |
| Briefing | Chat | 0/4 | 4/4 | 4/4 |
| Briefing | Briefing | 0/4 | 4/4 | 4/4 |

When the briefing came last every control retained it but lost both the sent copy and next draft. When chat came last every control lost the briefing, four retained the sent copy and three retained the draft. Closing order made no difference in these trials. The result is consistent with writing a stale copy of a whole record. The test establishes visible data loss without identifying one implementation cause for every app.

All assisted runs preserved the three pieces of state. This is a robustness check on four builds per group. The sixteen cells per group are dependent observations. The simulated backend does not test server synchronization, contention between simultaneous writes, or conflicts within a single text field.

Run factorial.py with 278 and 280 to fill missing recordings, summary.py to check hashes and aggregate, and compare.py to produce both pages. The three added runs per build reuse the original workflow with only the two action blocks or the order of closing reversed. The first cell comes from the original peer recordings. The setup directories retain attempts that ended before the trial because a module name was shadowed. Use verify.py Review, verify.py Revision and ballot_test.py for local checks.
