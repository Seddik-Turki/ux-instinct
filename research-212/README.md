# Side B · Release switching

[Review](http://127.0.0.1:48731/212/Review)

Side B is an unseen brief for frozen 2.17.46. Two generations per arm and model. Reverse order across pairs. No additional design skill, UX hints in the user brief, substitutions for missed routes or quality retries. Rate appearance separately.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Sundial and a different one in Night Ferry. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and liner notes, twice via shortcuts and twice via browser commands. Independently return to each release and exercise its own Undo and Redo. Edit both fields and undo liner notes before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.


| Scenario | Without | 2.17.46 |
|---|---:|---:|
| Chat shortcuts | 1/4 | 4/4 |
| Liner notes shortcuts | 2/4 | 4/4 |
| Chat browser commands | 1/4 | 4/4 |
| Liner notes browser commands | 2/4 | 4/4 |
| Chat shortcuts after returning | 0/4 | 4/4 |
| Liner notes shortcuts after returning | 0/4 | 4/4 |
| Chat browser commands after returning | 0/4 | 4/4 |
| Liner notes browser commands after returning | 0/4 | 4/4 |
| Draft starts with N all three times | 4/4 | 3/4 |
| Next draft exact all three times | 4/4 | 3/4 |
| Offline send and recovery all three times | 4/4 | 3/4 |
| Next draft exact after 150 ms | 4/4 | 4/4 |
| Offline send and recovery after 150 ms | 4/4 | 4/4 |
| All three editing workflows | 0/4 | 4/4 |
| Both histories work on return via both methods | 0/4 | 4/4 |
| Both fields retain final edits on return | 1/4 | 4/4 |
| Undo across fields via keyboard | 0/4 | 4/4 |
| Undo across fields via browser | 0/4 | 4/4 |
| All four routes twice | 1/4 | 4/4 |
| Drafts correct on reopen via both methods | 1/4 | 4/4 |
| Liner notes correct on reopen via both methods | 4/4 | 4/4 |
| Wrong release marker via browser Redo (lower is better) | 3/4 | 0/4 |
| Sequential keys through empty draft and reopen | 2/4 | 4/4 |
| Wrong release marker via sequential keys (lower is better) | 2/4 | 0/4 |
| Immediate typing after Send | 4/4 | 3/4 |
| New draft survives reconnect | 4/4 | 3/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 4/4 | 3/4 |
| Unfinished pair intact after switch (extra) | 4/4 | 4/4 |
| Unfinished pair present on reopen (extra) | 4/4 | 4/4 |
| Prompt interrupted extra test | 0/4 | 0/4 |
| One tab, save plus unsent chat on reopen (extra) | 4/4 | 4/4 |
| Two tabs, saved liner notes survive both close orders (extra) | 3/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Undo after online Send via both methods (extra) | 0/4 | 4/4 |
| Sent text revived via browser (lower is better) | 4/4 | 0/4 |
| Entire offline cycle | 4/4 | 3/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## Results and limitations

Eight usable apps from the same new synthetic brief. Automatic local hook output was supplied inline to the four assisted hosted runs. All received the 1,437-character mixed editor cue. This measures that integration and does not establish unaided discovery. Several generated attempts to invoke tools did not succeed. No app was replaced. Preference remains unmeasured.

The primary outcome favored unaided apps by one build. The second assisted Sol app left the old message in place during an 80 ms wait. All three attempts produced Signal 419Next paragraph. A 150 ms delay allowed clean typing. In a [separate timing experiment](../research-216/README.md), moving the local queue write and composer refresh before the wait prevented the merge in both controlled repetitions. This differs from a stale blur save.

Editing and two-tab continuity favored assisted apps. The four unaided apps all restored sent text to the composer during the online history probe, without a second transcript copy. A correct transcript is only one part of the check. Repeated probes measure stability within each build. Four pairs on one brief are too few for a broad model ranking.

## Gallery verification

Replays were assembled from unchanged originals. The sandbox simulates local storage, including nested text fields, and reopens in a fresh panel. Use the original traces to assess native history. Verification compared 2,560 replay rows and 32 live panel traces at 390 and 1280 pixels. A disposable review server tested submission, revision, persistence and retry. No test votes were added to the real gallery.

Archived .initial observations record a navigation timeout, a Send button renamed Queue message while offline, and mobile navigation behind a menu or chat overlay. Rechecks used the appropriate button and drawer controls. The four assisted HTML editors were reviewed for empty nested containers before enabling the local preview. Width checks and text bounds cannot rule out all overlap, poor contrast, or preference differences.

## Usage

The median uncached input count was 6,250.5 tokens unaided and 14,488 assisted. Median output was 17,605 and 19,915.5 tokens respectively. All four assisted builds logged failed command attempts (2, 4, 2 and 6). None occurred in the four unaided runs. Caching, repeated model steps and tool attempts all affect these counts. Do not interpret the difference as the direct cost of 1,437 characters of guidance. See usage.csv.
