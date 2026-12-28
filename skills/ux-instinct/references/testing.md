# Test a working flow before handoff

Start from a runnable build and a concrete goal. Use an isolated sample account or local fixture. Respect the host’s permissions and the user's scope for delegation, cost, data sharing and edits. Keep test observations out of the product. Use synthetic entries and stop before a real submission, purchase or deletion.

## Set up the run

Freeze the app, viewport, initial data and task. Pick an observable success condition and one adjacent action that must keep working. Keep these checks private. If a browser or delegation is unavailable, run feasible checks directly and name any missing coverage. Never count an imagined visit as a test.

For an authorized panel, launch separate participants and specialists in fresh contexts. Send each only its own brief, browser access and any needed testing reference. Use bounded concurrency. For a blind comparison, randomize the build labels and balance order. Keep each participant’s background, model, effort and task matched across the versions. Use a new session for the second build. Preserve the first attempt even if a later run succeeds.

## Participants

Provide a goal, no suggested controls. Use visible screenshots and ordinary pointer, keyboard or touch actions. Keep source, selectors, hints, scores and other reports out of reach. A job can supply context, such as a teacher shopping between classes. Avoid implying a person's abilities from their profession. Vary available model families and effort across profiles. These are synthetic perspectives. Do not project the ratings onto a human population.

Example brief for one participant

> You have a short break and want to start your order over. Empty the basket. Stop before checkout. Record your visual impression before interacting. Afterwards explain what you accomplished, any moment you got stuck and how hard recovery felt.

For a change of plan, disclose the next goal only when the first state occurs. Record actions, retries, observed state changes and abandonment independently of the self-report. A preference for a keyboard does not establish keyboard coverage.

## Specialists

Use a separate browser and fresh fixture for each. Give each a focused assignment and no build label. Adapt to available host tools. Playwright is useful for focus, state assertions, screenshots and reproducible steps. No particular package is required.

- **Exploration** — Follow the goal, change your mind, try an apparently available control and return to the task. Reproduce surprising behavior and capture the action and both states.
- **Functional** — Verify actual records, counts and totals against an independent calculation. Change state, reload, repeat and check recovery. Document what the fixture persists.
- **Keyboard and accessibility** — Use only keys after setup. Record focus on entry, immediately after a control disappears or becomes disabled, after Tab and Shift+Tab, and on Escape. Check names and focus return. Do not infer screen-reader coverage from keyboard tests.
- **Edge cases** — Try a narrow viewport, rapid repeated activation, empty results and interruption. Distinguish clipping from horizontal scrolling and a duplicate action from two intended changes.

Ten participants plus these four specialists is one study design. For a narrower request, choose only the roles that can answer it. Keep specialist findings outside the preference tally.

## Return evidence to the UX agent

Collect each report as goal, steps, expected outcome, actual outcome, evidence link or frame, severity, untested conditions and proposed retest. Keep model and effort metadata. Separate environment failures from application failures. Compare paired results, include ties and report incomplete sessions. Record a blocked click even if a participant reports no trouble.

For 3D inspection, score camera recovery, selection and visibility separately. Observe the actual highlighted part and camera target alongside the label. Record the first object actually hit. Count list recovery separately from a direct pick. Try a blank click while isolated. Restore the scene by keyboard, check focus, then resize and pick again. Verify the highlight disappears when cleared. Separate spontaneous discovery from tasks that explicitly require a shortcut.

Test discoverability by asking for the prior draft only after a restore has replaced it. Avoid naming Undo in the task. Record the action used and compare exact text before and after. Rate the resting design separately from feedback during editing. Identical first screenshots can still receive different ratings.

If recovery provides a shortcut, test the longer path independently. A shopper who uses Undo never exercises manual rebuilding. Count actions up to the same end state, including opening the cart for review. Keep scripted checks separate from participant ratings.

For scoped drafts, inspect both exact texts after reload and before sending. A draft badge alone cannot confirm the text. If a participant skips a check, mark it unverified and record the final state separately. After sending, reload again and score visible history separately from composer state. Document any fixture reset. Exclude interrupted pairs from aggregate comparisons and keep the evidence available.

Compact snapshots can omit descriptions and current state. Before reporting a missing cue, check the computed accessible name and description and the active link's `aria-current`. Test the transition as well, such as whether a draft description clears after sending.

Send the implementing agent a deduplicated list with impact, reproducible examples, contrary evidence, the smallest plausible correction and an acceptance check. For a review-only request, stop at recommendations. For an implementation, fix confirmed problems in a separate revision, preserve the resting design and rerun the failing path plus a nearby control. Check both function and perception. For example, a modal should keep its background inactive, make that state clear and offer an obvious way back. After removing an action, move focus to a logical active control.

Report what changed, what was retested and what is still unknown. A passing script confirms the exercised behavior. A claim of improved preference needs a fresh blind comparison. For study design and human validation, consult [evaluation](evaluation.md).
