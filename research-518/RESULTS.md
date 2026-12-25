# Results · read after voting

The tests support an interaction benefit for the supplied guidance over plain generation on these tasks. They do not establish that the newest revision improves visual preference. Both guided conditions passed the same major interaction checks, and the landscape stage issue persisted. The samples are small, with two repetitions per model per app per condition.

## Condition map

| Study | Plain | Previous | Revised |
|---|---|---|---|
| Plinth 509 | no hook | 2.18.31 | 2.18.32 |
| Marquee 515 | no hook | 2.18.32 | 2.18.33 |
| Fieldwork 516 | no hook | 2.18.32 | 2.18.33 |

The first ballot compares plain with revised. The second compares previous with revised. Differences between applications cannot be assigned to a single release. Each cell below counts apps passing a specific check.

## Messaging

Both models had the same results on these checks within each of the two messaging apps. Each row covers two runs of each model.

| App and check | Plain | Previous | Revised |
|---|---:|---:|---:|
| Plinth · undo and redo after a single insertion | 0/4 | 4/4 | 4/4 |
| Fieldwork · same check | 0/4 | 4/4 | 4/4 |
| Plinth · changed draft while Send was held, both variations | 0/4 | 4/4 | 4/4 |
| Fieldwork · same check | 0/4 | 4/4 | 4/4 |

In all eight plain chat builds the first Redo after two Undos brought back the previously sent text twice when each draft was inserted as a unit. With separate keypresses, walking the entire history restored only the newer text in all 24 builds. Two Undos alone may remove just two characters. The two_undo_grouped column in chat-results.csv measures grouping, not correctness. See chatcheck.py, history.py and report_chat.py.

For the cross-tab trials, all conditions sent once when the draft remained unchanged. In plain builds a held click sent the replacement draft or a new draft retyped to the original words. In guided builds the changed revision stayed unsent, survived reopening and sent on a fresh click. Keyboard activation of Send, releasing outside Send, switching rooms and returning, and the resized draft and Send checks passed in all 24 apps. Three ambiguous room tests were repeated using verified room-list buttons. See rooms.log.

A reachable Send button did not guarantee visibility of the last draft line. At 680 × 360 I observed the final line out of view in multiple guided builds, including three revised Plinth apps. A separate narrow-screen issue in Fieldwork covered part of a message with a floating Latest button. Another clipped the brand in the sidebar. Native phone keyboards were not emulated.

## Stage editing

| Marquee check | Plain | Previous | Revised |
|---|---:|---:|---:|
| Sol 6.2 · arrow hold undone and redone as a unit | 0/2 | 2/2 | 2/2 |
| Astra 6.3 · same check | 0/2 | 2/2 | 2/2 |
| Sol 6.2 · Escape restores a dragged wing on both sides | 0/2 | 2/2 | 2/2 |
| Astra 6.3 · same check | 0/2 | 2/2 | 2/2 |

All 12 handled single arrow steps on both sliders at all three sizes, direct dragging of both wings and local text undo. The hold test repeated four ArrowRight keydowns before keyup. The restored column includes the preceding undo sequence. It does not isolate resizing. Direct drag and cancellation were tested on fresh pages for each wing at visually selected points. One app needed scrolling to expose its artwork. See stage_results.py, stagecheck.py, direct.py and editor.py.

**The revised guidance did not solve landscape framing.** All 12 first-slider screenshots at 680 × 360 cropped the top of the set, and one placed virtually the entire set outside the view. Visible controls alone are an inadequate test. Verify the render surface and the affected part together after the browser scrolls to focus.

## Visual evidence

108 opening frames loaded with no page-wide horizontal overflow or reported script errors. Four views had text-rectangle flags. Inspection showed actual clipping in some layouts, while line-box intersections could also occur inside a single heading. This small set is not a count of all visual defects. Opening geometry did not catch the most important issue with the stage editors.

Preference is still unmeasured by this report. Record the opening-design decision before trying either app. Compare wins, ties and losses per app and model separately for each ballot. Later recognition may influence the revision comparison. Test submissions used disposable storage.
