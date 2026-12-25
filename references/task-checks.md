# Test the moment a person could lose the thread

Choose one applicable case. Use the existing screen and a realistic task. These are design hypotheses to verify, not a list of features to add.

## Someone starts in the middle

Open an inner link in a new tab with no prior visit. Without the home page, identify the current item, its section, and a way to continue. Do the link, heading and selected navigation describe the same place? Try both a valid link and a missing or restricted one. An authenticated user may need to sign in again. Keep the permitted destination without leaking private details. Preserve browser Back for people who arrived through the app. A relevant section link can serve direct visitors without a new breadcrumb bar.

## The result changed outside the user's view

At narrow width, apply a filter while the results are below the fold. Check what the person can see or hear without leaving the control. If needed, update an existing count, action label or accessible status. Announce settled results once. Keep focus during live filtering. Search A, type B and deliver A last. Check the query, scope, count, rows and empty message together. For explicit search, editing the pending text must not relabel the current results.

On a long form, make a mistake near the top and submit from the bottom. Can someone reach and correct it from where focus lands? Verify the field label, specific fix and focus remain visible above the software keyboard. Accept unambiguous formatting variations. Ask before interpreting an ambiguous date, unit or identifier. Preserve meaningful leading zeros.

## The same gesture could act on something else

Press a tool shortcut with the canvas focused, then while editing a label and again during text composition. Honor the active mode. Keep the current tool discernible at the point of use. If a control targets a row, open it and reorder the list. Act on the original object or close the interaction. Test with two similar names and after the layout collapses. A strong visual grouping that points at the wrong record is a functional defect.

For an irreversible command, test two near-identical records. Can someone tell which one will change without closing the dialog? Include the distinguishing context beside the consequence. Keep the safe choice reachable. Revalidate the target on commit. For a reversible action prefer a reliable undo where appropriate.

## A shortcut through a complex decision

Give a person two realistic options that differ on one consequential term. Can they compare the same attribute in the same units without memorizing a previous screen? Preserve the chosen option and its cost when changing one input. Provide a way to correct an inferred default. Use existing labels and alignment before adding help text. Avoid removing details that determine eligibility, charges or reversibility.

For small neighboring controls, try their visible edges by touch. A larger invisible hit area must never steal taps from the next control. Check the same grouping at narrow widths and without color. If instructions are essential to a later step, keep them accessible while that step is underway.

## The request left the browser, but did it work?

In a test fixture, accept the write and drop its reply. Distinguish acknowledgment, completion, rejection and an unknown result. Look up the operation before repeating it, or retry the same intent with an idempotency key supported by the server. A client-only button lock cannot guarantee a single accepted write. If verification is unavailable, preserve safe input and provide a way to check before repeating a consequential action. Never retry an actual purchase as a test.

Dismiss the notification and return through normal navigation. Verify the correct object changed once. If a further action is mandatory, such as confirming an address, state that step before claiming completion. Leave optional setup skippable.

## Before and after

Record one concrete obstacle and what would count as success. Hold viewport, data, starting state and input constant. Capture the resting screen and the moment after the action. Test one adjacent case where the behavior must stay inactive. For human review, ask for the goal first and withhold shortcut hints until the unaided attempt ends. Keep visual preference, task completion and recovery separate. Report the observation, tradeoff and remaining uncertainty. Pixel equality at rest does not establish usability.

## Sources and limits

- Steve Krug, *Don’t Make Me Think*, second edition, chapters 2–7 and 9–11. Scanning, navigation from an unfamiliar starting point and observing unaided tasks.
- Jeff Johnson, *Designing with the Mind in Mind* (2010), chapters 1–3 and 5–12. Attention near the action, recognition, consistency and responsiveness.
- Don Norman, *The Design of Everyday Things*, revised edition, chapters 1–6. Mapping, mode errors, feedback, recovery and testing the right problem.
- Cliff Kuang and Robert Fabricant, *User Friendly*, chapters 1, 3–5 and 7–10 and afterword. Trust, inclusion, unintended incentives and the complete journey.
- Tom Greever, *Articulating Design Decisions*, chapters 2–3, 10–15 and 17. Resolve the concern behind requested changes and explain the tradeoff with observable evidence.
- [Laws of UX](https://lawsofux.com/) provides prompts for investigation. See [selective attention](https://lawsofux.com/selective-attention/), [familiar conventions](https://lawsofux.com/jakobs-law/), [working memory](https://lawsofux.com/working-memory/), [target acquisition](https://lawsofux.com/fittss-law/) and [aesthetic bias](https://lawsofux.com/aesthetic-usability-effect/). Avoid fixed menu counts, artificial progress and mandatory delays. The scenarios here are engineering applications, not findings that these exact fixes have been tested by the authors.
