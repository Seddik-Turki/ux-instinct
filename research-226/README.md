# Foley · Project switching

[Review](http://127.0.0.1:48731/226/Review)

Foley is an unseen brief for frozen 2.17.50. Two generations per arm and model. Reverse order across pairs. No additional design skill, UX hints in the user brief, substitutions for missed routes or quality retries. Rate appearance separately.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Night Ferry and a different one in Footfall. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and design brief, twice via shortcuts and twice via browser commands. Independently return to each project and exercise its own Undo and Redo. Edit both fields and undo design brief before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.

Supplement. In a separate run, hold setTimeout callbacks scheduled by the local Send click until after typing the next sentence. Record focus, verbatim draft and transcript before and after release. Check online and offline in independent sessions. Distinguish apps that schedule no timer. This is a diagnostic and does not replace the real-time primary.

Replicate the primary offline test on the new brief. Also try submitting identical text twice on purpose and reconnect twice. Keep local queue acceptance separate from delivery.


| Scenario | Without | 2.17.50 |
|---|---:|---:|
| Starts without a script error | 3/4 | 4/4 |
| Chat shortcuts | 1/4 | 0/4 |
| Sound brief shortcuts | 3/4 | 3/4 |
| Chat browser commands | 1/4 | 0/4 |
| Sound brief browser commands | 3/4 | 3/4 |
| Chat shortcuts after returning | 0/4 | 0/4 |
| Sound brief shortcuts after returning | 0/4 | 0/4 |
| Chat browser commands after returning | 0/4 | 0/4 |
| Sound brief browser commands after returning | 0/4 | 0/4 |
| Draft starts with N all three times | 2/4 | 4/4 |
| Next draft exact all three times | 2/4 | 4/4 |
| Offline send and recovery all three times | 1/4 | 4/4 |
| Next draft exact after 150 ms | 2/4 | 4/4 |
| Offline send and recovery after 150 ms | 1/4 | 4/4 |
| All three editing workflows | 0/4 | 0/4 |
| Both histories work on return via both methods | 0/4 | 0/4 |
| Both fields retain final edits on return | 2/4 | 0/4 |
| Undo across fields via keyboard | 0/4 | 0/4 |
| Undo across fields via browser | 0/4 | 0/4 |
| All four routes twice | 1/4 | 0/4 |
| Drafts correct on reopen via both methods | 1/4 | 0/4 |
| Sound brief correct on reopen via both methods | 3/4 | 4/4 |
| Wrong project marker via browser Redo (lower is better) | 1/4 | 4/4 |
| Sequential keys through empty draft and reopen | 1/4 | 2/4 |
| Wrong project marker via sequential keys (lower is better) | 1/4 | 2/4 |
| Immediate typing after Send | 2/4 | 4/4 |
| New draft survives reconnect | 1/4 | 4/4 |
| First marker appears once after reconnect | 3/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 2/4 | 4/4 |
| Unfinished pair intact after switch (extra) | 3/4 | 2/4 |
| Unfinished pair present on reopen (extra) | 2/4 | 1/4 |
| Prompt interrupted extra test | 0/4 | 2/4 |
| One tab, save plus unsent chat on reopen (extra) | 2/4 | 4/4 |
| Two tabs, saved design brief survives both close orders (extra) | 1/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 1/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Undo after online Send via both methods (extra) | 0/4 | 0/4 |
| Sent text revived via browser (lower is better) | 2/4 | 4/4 |
| Timer probe offline (extra) | 1/4 | 4/4 |
| Timer actually held offline (coverage) | 1/4 | 0/4 |
| Timer probe online (extra) | 1/4 | 4/4 |
| Timer actually held online (coverage) | 1/4 | 0/4 |
| Two deliberate sends, two reconnects and a private draft | 2/4 | 4/4 |
| Composer empty after each intended send | 3/4 | 4/4 |
| Entire offline cycle | 1/4 | 4/4 |
| No excess document width across 57 sizes | 3/4 | 4/4 |
| No DOM text warnings at four widths | 2/4 | 3/4 |

## Reading the results

[Per-build data](results.csv) · [Usage](usage.csv) · [Separate local fixes](http://127.0.0.1:48731/230/Review)

The same synthetic prompt was used twice per arm on Astra 6.3 and Sol 6.2. The automatic local hook supplied 743 characters of inline guidance to each assisted generation. It recognized offline messaging but missed document editing in “revise the sound brief”. These are results for the frozen route including that miss. The prompt subsequently informed 2.17.51 development. A follow-up with the revised cue is a diagnostic on a known prompt.

One control failed on startup in both viewport sizes because the waveform calculation used an unparenthesized negative base before exponentiation. The original is in the gallery. Its interaction cells are blank in results.csv and labeled Startup error in the replay. Positive success rates use all four builds per arm. Error counts marked lower is better should be read among runnable builds. Where a modal blocks concurrent edits, that workflow is unavailable and counts as incomplete. The local syntax and messaging changes in study 230 are excluded.

The deliberate repeat test explicitly replaces leftover composer text before sending the second copy. It requires two transcript copies and a private draft after reconnecting twice and reopening. A separate metric tests whether the app itself cleared the composer. Timer probes are diagnostic. Storage and network are simulated. A transcript count does not establish server delivery.

The phone navigation adapters were updated after inspecting the offscreen menu and separate chat drawer. The first Sol control uses a textarea for the displayed brief, so the corrected departure probe reads its value. Earlier attempts have .initial suffixes. Raw generated pages are unchanged. The gallery approximates storage in sandboxed previews. Use the recorded data for original behavior. No visual preference has been inferred.

For the app that mounts just one panel, the harness opens Engineer chat and Sound brief using their native tabs and edits the Concept field. During two-tab editing the hidden draft is marked Separate tab while an edit is active. Tests that require both panels in the same view are marked unavailable. One other build uses a modal editor.

Two desktop DOM warnings flagged the project name and reel label. Inspection of the 1280-pixel screenshots showed visible separation in both. A heading box overlapping a label box does not establish overlapping letters.

The gallery matched 2,768 replay rows, including 346 startup placeholders, and 32 panel checks. Four panel checks verified the nonstarting state. A preview-only fallback ignores a denied history URL update in one project switch. The four affected panel checks then agreed with the source app. Submission, edits, failure handling and retry passed on a disposable server.

Median uncached input was 940 tokens without and 7,671.5 with guidance. Median output was 19,322 and 20,127. Two failed tool commands were logged in one assisted generation. Cache hits differed substantially.
