# Floret · Project switching

[Review](http://127.0.0.1:48731/234/Review)

Floret is an unseen brief for frozen 2.17.51. Two generations per arm and model. Reverse order across pairs. No additional design skill, UX hints in the user brief, substitutions for missed routes or quality retries. Rate appearance separately.

Primary test. Click Send offline then type Next paragraph immediately without clicking again, in three separate fresh runs. Compare first character and entire draft, verify one submitted message and no private draft in the transcript after reopening and reconnecting. Record an additional delayed comparison with 150 ms before typing. Retain all scored attempts.

Secondary. Require correct transfer, return and mixed editing. Insert one marker in Citrus and a different one in Afterglow. Undo twice then redo twice. Verify exact values, focus, return and restart for chat and floral brief, twice via shortcuts and twice via browser commands. Independently return to each project and exercise its own Undo and Redo. Edit both fields and undo floral brief before chat. Repeat in reverse for recovery by redoing both in their initial edit order. Check switching offline, unsaved work, two-tab closing order, sequential keys, widths and text collisions separately. Use Save when offered except for the unsaved work check. Keep original generated outputs immutable.

Supplement. In a separate run, hold setTimeout callbacks scheduled by the local Send click until after typing the next sentence. Record focus, verbatim draft and transcript before and after release. Check online and offline in independent sessions. Distinguish apps that schedule no timer. This is a diagnostic and does not replace the real-time primary.

Replicate the primary offline test on the new brief. Also try submitting identical text twice on purpose and reconnect twice. Keep local queue acceptance separate from delivery.

Co-primary outcome. Require independent chat and floral brief Undo and Redo on project return with both keyboard shortcuts and browser commands. Include startup failures in the denominator. Predeclare the comparison before generating. No rerouting after freezing.


| Scenario | Without | 2.17.51 |
|---|---:|---:|
| Starts without a script error | 4/4 | 4/4 |
| Chat shortcuts | 0/4 | 4/4 |
| Floral brief shortcuts | 2/4 | 4/4 |
| Chat browser commands | 0/4 | 4/4 |
| Floral brief browser commands | 2/4 | 4/4 |
| Chat shortcuts after returning | 0/4 | 4/4 |
| Floral brief shortcuts after returning | 0/4 | 4/4 |
| Chat browser commands after returning | 0/4 | 4/4 |
| Floral brief browser commands after returning | 0/4 | 4/4 |
| Draft starts with N all three times | 4/4 | 4/4 |
| Next draft exact all three times | 4/4 | 4/4 |
| Offline send and recovery all three times | 1/4 | 4/4 |
| Next draft exact after 150 ms | 4/4 | 4/4 |
| Offline send and recovery after 150 ms | 1/4 | 4/4 |
| All three editing workflows | 0/4 | 3/4 |
| Both histories work on return via both methods | 0/4 | 4/4 |
| Both fields retain final edits on return | 1/4 | 4/4 |
| Undo across fields via keyboard | 0/4 | 3/4 |
| Undo across fields via browser | 0/4 | 3/4 |
| All four routes twice | 0/4 | 4/4 |
| Drafts correct on reopen via both methods | 0/4 | 4/4 |
| Floral brief correct on reopen via both methods | 4/4 | 4/4 |
| Wrong project marker via browser Redo (lower is better) | 3/4 | 0/4 |
| Sequential keys through empty draft and reopen | 0/4 | 4/4 |
| Wrong project marker via sequential keys (lower is better) | 3/4 | 0/4 |
| Immediate typing after Send | 4/4 | 4/4 |
| New draft survives reconnect | 1/4 | 4/4 |
| First marker appears once after reconnect | 4/4 | 4/4 |
| Offline edit, switch, restart, reconnect and recheck | 1/4 | 4/4 |
| Unfinished pair intact after switch (extra) | 0/4 | 3/4 |
| Unfinished pair present on reopen (extra) | 0/4 | 3/4 |
| Prompt interrupted extra test | 4/4 | 1/4 |
| One tab, save plus unsent chat on reopen (extra) | 1/4 | 4/4 |
| Two tabs, saved floral brief survives both close orders (extra) | 4/4 | 4/4 |
| Two tabs, unsent chat survives both close orders (extra) | 0/4 | 4/4 |
| Two tabs, both close orders complete (extra) | 0/4 | 4/4 |
| Undo after online Send via both methods (extra) | 0/4 | 4/4 |
| Sent text revived via browser (lower is better) | 4/4 | 0/4 |
| Timer probe offline (extra) | 1/4 | 4/4 |
| Timer actually held offline (coverage) | 0/4 | 0/4 |
| Timer probe online (extra) | 1/4 | 4/4 |
| Timer actually held online (coverage) | 0/4 | 0/4 |
| Two deliberate sends, two reconnects and a private draft | 1/4 | 4/4 |
| Composer empty after each intended send | 4/4 | 4/4 |
| Entire offline cycle | 1/4 | 4/4 |
| No excess document width across 57 sizes | 4/4 | 4/4 |
| No DOM text warnings at four widths | 4/4 | 4/4 |

## Interpretation

[Per-build data](results.csv) · [Usage](usage.csv) · [Keyboard and layout diagnostics](supplement.csv)

Astra 6.3 and Sol 6.2 each generated two pairs. Four builds per arm share one brief, so additional trials measure repeatability inside those builds. Visual preference requires separate human votes.

All eight accepted immediate typing and delivered one copy. The difference emerged on reopen. All four assisted builds and one control retained the private follow-up in all three fresh trials. Browser Redo put another project's marker into the second draft in three controls. Browser Undo brought back sent text in all four controls. Neither happened in the four assisted builds.

A modal blocks concurrent access to the two fields in four controls and one assisted app. They count as incomplete on the simultaneous editing and unfinished switch tasks. The guard column includes these dialogs. It does not imply loss of a saved edit. No delayed callback was caught by the timer probe, so the probe provides no evidence about slow delivery.

### Keyboard and layout follow-up

Four assisted builds and two controls offered editable quantities. All six moved one unit with Up, reversed with Down and saved another Up. The two read-only recipes are unavailable in this diagnostic. The brief only asked to show quantities.

All four assisted builds also retained the unsent chat through saving, switching and reopening. Both controls with editable quantities lost the message even after switching and reopening without editing any quantity. One also cleared it as soon as an unchanged recipe was saved. The tests isolate a draft lifecycle problem from arrow handling.

The long reference wrapped without exceeding the log in 32 of 32 checks at 320, 390, 820 and 1280 pixels. The home and other columns flag possible clipped controls as well as text intersections. Their positive flags were accessibility labels styled sr-only or visually-hidden. Text rectangles do not measure illustrations covering prose or overall aesthetics. For example, in one 390-pixel view flowers sit under part of the brief.

### Audit

All assisted runs used the same frozen 1,450-character inline hook. The local runner appended the result before generation. Independent discovery remains unmeasured. Median uncached input was 7,525.5 without and 16,549.5 with guidance. Median output was 17,943 and 22,214.5 respectively. Eleven unsuccessful command attempts were logged in assisted runs. Token differences include tool use. The subsequent .52 and .53 candidates were not used.

Original HTML was hash checked. The first gallery preflight mistook a local pickup variable for navigation. The exception is limited to that declaration. The test harness was corrected to recognize a modal around an iframe, open a visible read-only editor and use the phone navigation menu. Original diagnostic failures remain locally as .initial files. No app was regenerated.

### Follow-up check for the skill

Type a message, open a sibling editor, save without changes and return. Repeat with a keyboard change. Check the same draft after switching away and back, and once more after reopening. Commit only the edited fields. If saving triggers a rerender, preserve the live draft under its conversation ID and avoid replacing the focused input. Compare against switching without opening the editor.

The live gallery check verified 2,768 recorded rows. Two initial mobile panel attempts used the desktop path. After adding the mobile menu step the same two panels were rechecked. Initial observations are preserved locally. Submit, editing, persistence and retry were tested against a disposable server.
