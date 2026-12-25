# Cuehouse · Study 99

[No skill vs revised](http://127.0.0.1:48731/99/Review) · [Previous vs revised](http://127.0.0.1:48731/99/Revision)

Rate design first. Choose a saved outcome and inspect both rooms. These are local storage snapshots after closing two real browser tabs. Changing outcome resets both panels. The demos do not exchange real messages. Submit votes saves to the local review inbox. Both galleries reuse the two new builds, so defer revealing. Standalone copies have local voting and CSV backup.

## Separate changes in overlapping tabs

| Passed | No skill | 2.17.5 | 2.17.6 | Revised |
|---|---|---|---|---|
| One tab, notes + draft | 2/2 | 2/2 | 2/2 | 2/2 |
| Different notes documents | 0/2 | 1/2 | 0/2 | 2/2 |
| Notes + draft, notes tab closed first | 0/2 | 1/2 | 0/2 | 2/2 |
| Notes + draft, chat tab closed first | 0/2 | 1/2 | 0/2 | 2/2 |
| Different rooms’ drafts | 0/2 | 1/2 | 0/2 | 2/2 |
| Distinct sends to one thread | 0/2 | 0/2 | 0/2 | 2/2 |

Each test opened tabs before typing, confirmed that the first marker was stored, saved the second change, closed both tabs and inspected a fresh tab. Writes were staggered. Storage columns in checks.csv mean both marker strings existed after the second write. The outcome columns require the right content in the right UI after reopening. Two builds per group, one each for Astra and Sol, using one synthetic brief. The three historical groups were retested on the same sequences. This is a same-brief regression study. The two generated apps were unedited and received the revised automatic inline hint via an adapter. No separate design skill.

## Important remaining risks

A supplementary test replaced the entire same-room draft in tab B while tab A displayed its original text. When tab A clicked Send, Sol sent the original once and retained the new text. Astra retained the newer draft but sent nothing on the first attempt. The gallery replays this initial outcome. The earlier exploratory prepend test was superseded because one app synchronized before typing.

In six additional runs per new app, the Send click held for 0, 125 or 250 ms twice each. Astra passed both immediate clicks and sent the other tab’s newer text in all four delayed clicks. Event logs show a blur and replacement of the editor between pointer down and click. Sol passed six of six. The manually modified Astra prototype kept unsent text stable and checked the pressed revision at click time. It passed all six repeats. This extra prototype is excluded from the model scores and galleries. It has not been verified for other conflicts, keyboard activation or device types. See timings.csv and the recorded events.

Both new apps retained native and keyboard undo, offline recovery, text selection, tab navigation and twelve immediate ordinary typing reloads in total. Astra did not persist a confirmed Japanese character in either field while focused, even after 1.8 seconds. The character persisted after blur. Both apps kept unconfirmed text out of storage. See imecheck.json. No general data safety claim follows from these limited sequences.

## Candidate and review

2.17.8 is experimental. The package narrows the changed reminder to local storage in the mixed editor and chat route. It also recognizes spaced browser storage names in simulated-backend briefs. Both package copies reproduce the 1,431-character frozen hint. It passed 92 unit tests, 334 historical checks, 13 installation prompts and four exclusions. The checks can overlap. No live installation. The extra manual fix is excluded from the skill.

Two galleries passed 128 panel checks at desktop and phone widths in Edge including replay values. Temporary inbox checks covered submission, updates and retry. Scripts require sibling research folders and Playwright. No physical phone, real operating system input method or cross-browser verification. Human design preference remains open.
