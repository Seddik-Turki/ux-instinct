# Knuckle · hidden tab recovery

[Try the recovery comparison](http://127.0.0.1:48731/405/Review). Choose Replay tests for the tab transitions. Full screen preserves a live app. The arrow opens an independent copy. Link tab shares one side's simulated practice state. Submit saves votes locally.

This follow-up reuses the eight unchanged Knuckle apps from [study 404](../research-404/README.md), including the same four controls. No new model calls, prompt changes or retries for poor behavior. The comparison uses its own local ballot and blind side assignments. Returning reviewers may recognize the apps. This is additional coverage of one brief, not a second generation sample.

## Findings in Edge

| Observed behavior | Without skill | With 2.18.4 |
| --- | ---: | ---: |
| Angle returned to its starting value while hidden in both drag scenarios | 0/4 | 4/4 |
| Angle stayed restored through return, further movement, release and reload | 0/4 | 4/4 |
| Reopening after closing the hidden tab restored both joint angles | 0/4 | 4/4 |
| Both note fields retained after hidden close | 4/4 | 4/4 |
| Unsent message retained after hidden close | 3/4 | 4/4 |
| First draft and notes appeared together in the second tab | 3/4 | 4/4 |
| Newer fabrication edit and one sent message survived closing the older tab | 2/4 | 4/4 |

Two controls lost the sent message and the newer note when the older hidden tab closed. The message appeared again as an unsent draft. Another control lacked a shared draft and needed the message retyped for the separate send check. All eight showed local send success before the older tab closed. See results.csv and captures/ for the exact observations.

## Visibility checks

The ordinary automated browser kept pages visible even when focus moved. The visibility.py and window.py pilots reproduced this. natural.py creates a temporary copy of the local Playwright driver and changes only its startup focus emulation flag. It restores the launcher and removes the temporary copy on exit. It does not change the installed package, the app or any DOM visibility property. The browser uses an offline profile with temporary storage. Neutral fixture checks showed native blur and trusted visibilitychange events first to hidden, then to visible. No synthetic visibility events are dispatched.

Each drag trial requires real movement before the interruption, a trusted pointerdown, a trusted transition to hidden, no earlier release or cancellation and a direct read of hidden state without focus. The return trials also require a trusted transition back to visible. All 16 drag trials met these conditions. Both blur and visibility events occur, so this test cannot attribute cancellation to one specific event. It does not simulate a killed process or power loss. The other eight tests independently check that the older tab remained hidden throughout the edit and send in the newer tab. The native replay uses actual local browser storage. The live comparisons simulate it separately for each side.

## Reproduction

Read protocol.md and sync_protocol.md. Run natural.py on a compatible Windows Playwright installation with Edge. Then run trials.py and background.py in an empty copy of this study alongside research-404. Run audit405.py and gallery_build.py once. The existing captures and gallery are preserved on rerun. The temporary driver experiment checks its exact replacement before proceeding and may require adjustment on a different Playwright version. Use Python UTF-8 mode.

All 24 initial edit sets were checked for the inserted strings. Replay verified 13 entries on each side of four pairs at 390 and 1280 px, totaling 208 image, caption and fit checks. No replay page errors recorded. All eight fullscreen transitions and independent tabs passed, including actual Send. Disposable ballot tests passed partial save, update, persistence, flags, failure and retry. See steps.py, live_tab.py, allFull.py and ballot_test.py.
