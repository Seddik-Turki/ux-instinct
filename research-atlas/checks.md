# Interaction tests by topic

Each case is a proposed check. A matching topic ID only indicates shared vocabulary with v2.2. No generated app has been scored here.

## address

### Offer manual entry without selecting a suggestion. Preserve already typed values and adapt required fields to supported destinations.

Try a new address absent from results and a failed lookup. Enter it manually and verify all lines survive review and editing.

**Boundary** — Manual entry does not guarantee delivery. Explain coverage and validation failures independently.

[GOV.UK Design System](https://design-system.service.gov.uk/patterns/addresses/) · Source text · How an address lookup works and Textarea

## agency

### Allow an exit from optional setup and a way back to skipped work.

Skip the tour and complete a task. Reopen the tour from help without resetting work.

**Boundary** — Keep required consent and authorization explicit.

[Apple Developer](https://www.youtube.com/watch?v=Xa9L2yx_QH8) · Video frame · 2:17–2:25 · Agency, then official transcript on forgiveness

## availability

### Make unmet conditions readable without hovering a disabled button.

Leave a required input blank and try to discover what is missing using only Tab and reading order.

**Boundary** — Enforce permission and validation checks independently.

[NNgroup](https://www.youtube.com/watch?v=uEjidraxhAw) · Video frame · 3:10 · tips and author description

## bidi

### Isolate interpolated titles or names and mark embedded runs with their appropriate direction. Use bdi or dir=auto for unknown content when appropriate.

Place an Arabic title containing C++ in an English sentence. Check the plus signs, quotation marks and surrounding punctuation, then copy it back to plain text.

**Boundary** — Automatic direction alone cannot reliably resolve every nested token. Do not reverse stored strings.

[W3C Internationalization](https://www.w3.org/International/articles/inline-bidi-markup/) · Figure · Nested phrases • Arabic title inside English

### Prefer directional markup. When only plain text is supported, isolate the inserted phrase with balanced Unicode direction controls in display output.

Test a Persian title ending with a parenthesized Latin acronym in a plain text notification followed by an English suffix. Check order and punctuation.

**Boundary** — Avoid injecting display controls into identifiers or saved user text. A tooltip alone cannot serve as a required instruction.

[W3C Internationalization](https://www.w3.org/International/questions/qa-bidi-unicode-controls) · Figure · Changing the direction of an inline range • Persian tooltip pair

## bulk

### Calculate a page checkbox from eligible IDs on that page. Keep the total selected count separate.

With ten plus four rows, select three and then four on page one. In both cases page two starts unchecked.

**Boundary** — A control explicitly spanning all matching records must report that wider scope.

[shamelio](https://github.com/TanStack/table/issues/6039) · Source text · Scenarios 1 and 2

### Track a stable range anchor and resolve it against the current visible order.

Sort descending. Shift-select upward across a disabled row. Check the inclusive range, skipping the disabled row.

**Boundary** — If the anchor has disappeared, establish a new one without silently spanning unloaded rows.

[agammann](https://github.com/TanStack/table/discussions/6000) · Source text · Oct 10 comment

### Make selecting a page equivalent to checking its eligible rows individually. Deselect only that page.

Filter to two pages. Select both headers, uncheck page two and inspect the pending action IDs for page one.

**Boundary** — For single-page-only actions explicitly disclose the scope before navigating.

[olzhas-kalikhan](https://github.com/mui/mui-x/issues/14074) · Source text · Filtered pagination steps

### Track each item result. Keep failures discoverable and retry only failed IDs.

Delete three simulated files. Return one success and two lock errors. Expect counts of one and two and only two requests on retry.

**Boundary** — For an atomic transaction that rolled back, report no committed changes.

[kyteinsky](https://github.com/nextcloud/server/issues/43228) · Source text · Bug description and reproduction

### Keep selection reachable on touch and keyboard. Show applicable bulk actions, count and clear once rows are selected.

Select by keyboard without hovering. Clear the last row and verify the action bar disappears without losing logical focus.

**Boundary** — For disabled actions, explain missing permissions or incompatible records instead of silently ignoring input.

[Pencil & Paper](https://www.pencilandpaper.io/articles/ux-pattern-analysis-enterprise-data-tables) · Source text · Multi-select & bulk actions

## calendar

### Keep an editable date field or equivalent keyboard path alongside the calendar.

Without a mouse enter a leap day, revisit the picker, then verify the committed day.

**Boundary** — Show applicable date constraints and reject unavailable days consistently.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=93UgG72os8M) · Video frame · 0:27 · plus WAI script

### For ambiguous dates show a localized month and full year, using locale-aware formatting for abbreviations.

Compare June and July in a narrow French picker, then check that the selected date is identical in review and confirmation.

**Boundary** — Numeric dates work in constrained contexts with an explicit order. Do not impose Gregorian conventions on other calendars.

[W3C Internationalization](https://www.w3.org/International/questions/qa-date-format) · Source text · Option Two and Summary

### Ask only for useful precision. Preserve uncertainty and show the resolved date beside a relative choice where ambiguity matters.

Submit a month-only answer. Verify that review and export do not invent a first day. Test tomorrow at a month boundary.

**Boundary** — A scheduled appointment requires a precise time. Clarify which time zone resolves relative choices.

[GOV.UK Design System](https://design-system.service.gov.uk/patterns/dates/) · Source text · Approximate dates and relative dates

### Keep birthdays and date-only fields as calendar values through persistence, localization and editing.

Save a birthday in Tokyo. Reopen in Los Angeles and check the same calendar day appears in the field, detail and export.

**Boundary** — A flight departure is a zoned event, even if a list initially shows only its day.

[MDN contributors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate) · Source text · Description • all-day event

## cancellation

### Place cancellation alongside renewal information on the membership surface, reachable through visible account navigation.

Using only a keyboard at 200% zoom, open an active subscription from account settings. Locate the cancellation path by name, without opening benefits or searching help.

**Boundary** — If another provider owns billing, identify it and deep-link to management with clear fallback instructions.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=17) · Figure · 2021 report • page 17

### Use consistent membership terms and a direct path to completing cancellation. Keep retention offers optional.

Decline an offer once, then switch viewport sizes mid-flow. Verify no additional offer or survey blocks cancellation and no dismissal enrolls the user in an alternate plan.

**Boundary** — A material consequence such as irreversible data deletion may warrant a distinct confirmation explaining that consequence.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=20) · Figure · 2021 report • page 20

### Make the requested action identifiable at the decision point. Differentiate pause, scheduled end and renewal reminders in both UI and persisted state.

Choose pause on a test account, reload and verify the resume date. Separately choose a reminder and verify it neither pauses nor extends the term. Ensure cancellation remains available from both states.

**Boundary** — Only offer states that the billing provider supports. Never present a reminder as a completed exit.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=23) · Figure · 2021 report • page 23

### State exact access end, last charge and any refund before the final action. Reflect the same terms after completion.

Use two synthetic accounts near a billing boundary. Cancel one now and one at period end. Refresh and advance a test clock. Check entitlement, renewal flag, invoice and refund independently.

**Boundary** — A scheduled end is sufficient when immediate cancellation is unavailable. Do not promise refunds that the service cannot issue.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=24) · Figure · 2021 report • page 24

### Keep the cancellation receipt durable and independent from reactivation. Require a fresh affirmative action to resume billing.

After cancellation, reopen the receipt, follow the benefits link, navigate Back and refresh. Verify no reactivation event and no duplicate billing operations.

**Boundary** — If reactivation is supported, disclose the new start date, renewal amount and effect on remaining access before confirmation.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=25) · Figure · 2021 report • page 25

## chart

### Give a chart a question, range and units. Expose individual values without hover.

Compare a missing day with a genuine zero via keyboard or an equivalent table. Verify both against the source data.

**Boundary** — Do not replace missing observations with zero unless the data contract warrants it.

[Apple Developer](https://www.youtube.com/watch?v=qHnVSQkv8vQ) · Video frame · 4:32 · Sales axes, plus transcript on VoiceOver

## chat

### Anchor the message being read and its viewport offset across prepends and resize events.

Scroll up, prepend history, then expand an attachment above the anchor. Check the same line remains visible.

**Boundary** — Continue following new messages for someone already pinned to the bottom.

[bwindels](https://github.com/element-hq/element-web/issues/8565) · Source text · Related bugs and algorithm update

### Resolve a quoted message by ID, load surrounding history, highlight it and retain a return position.

Follow a loaded quote twice, returning to latest between jumps. Check target visibility each time. Repeat for an older page and a deleted target.

**Boundary** — Respect access limits. Explain unavailable targets without revealing restricted content.

[ShadowJonathan](https://github.com/element-hq/element-web/issues/25301) · Source text · Steps to reproduce and caveat

### Bind the reply to a stable target and display its current destination. Surface changes of audience before sending.

Move adjacent messages, then separately move the quoted message. Verify recipient, thread and draft content before sending.

**Boundary** — If permissions changed, stop delivery and preserve the draft where allowed.

[dnlklmn](https://github.com/zulip/zulip/issues/40937) · Source text · First moved-topic case

### Keep the focused field, destination and sending controls reachable as the visual viewport shrinks.

Start a new message before selecting a destination, then repeat with a quoted reply and rotate the device.

**Boundary** — Avoid adding a fixed keyboard-height spacer for hardware keyboard users.

[alya](https://github.com/zulip/zulip/issues/36676) · Source text · Mobile web report

### Restore destination, content, attachments and preview from the same draft revision.

Preview A, switch to B and finish rendering A last. Verify only B appears and would be sent.

**Boundary** — For slow rendering show a temporary pending state instead of stale content.

[bgilbert](https://github.com/zulip/zulip/issues/5951) · Source text · Steps 1–5

### Test multilingual drafts and received messages independently. Respect per-paragraph direction and preserve selection during composition.

In an English chat type a Latin mention followed by Urdu, then edit in the middle. Check caret placement, punctuation, deletion and the sent message.

**Boundary** — Native text systems and web dir=auto apply different heuristics. Avoid manually flipping the caret on every keystroke.

[Apple Developer](https://developer.apple.com/videos/play/wwdc2025/222/) · Source text · WWDC25 transcript • bidirectional text and Urdu composition

## checkout

### Commit ordinary field changes through normal continuation.

Edit quantity and immediately continue. Verify totals reflect the edit.

**Boundary** — Explicit redemption may still require confirmation.

[Baymard Institute](https://www.youtube.com/watch?v=hqCnx8IAj5o) · Video frame · 0:34–0:49 · plus video description

### Show guest purchase beside sign-in.

Try checkout signed out on mobile and desktop without a password.

**Boundary** — Do not bypass required account access.

[Baymard Institute](https://www.youtube.com/watch?v=8ZsOd5VVz4g) · Video frame · 0:24–0:31 · plus video description

### Only expose fields relevant to the active payment method. Keep the total in view.

Switch from a partially entered card to another method. Check that hidden fields neither block submission nor receive focus on error.

**Boundary** — If no safe default exists, wait for explicit selection.

[Baymard Institute](https://baymard.com/blog/checkout-page-design-examples) · Source text · GoPro mobile payment

### Keep the guest path visible when the first field receives focus.

Open checkout on a short phone with keyboard raised and reach guest checkout.

**Boundary** — Account-only products should explain eligibility early.

[Baymard Institute](https://www.youtube.com/watch?v=kdy6QEe_sOE) · Description · YouTube description only

### Label the next action with the selected provider.

Switch from card to wallet and back. Check CTA and actual destination.

**Boundary** — Use final commitment copy when pressing really places the order.

[Baymard Institute](https://www.youtube.com/watch?v=NVhlWb64xIc) · Description · YouTube description only

### Differentiate review from commitment.

Advance to review and verify no order was created.

**Boundary** — Single-step payments require explicit final copy.

[Baymard Institute](https://www.youtube.com/watch?v=MKDW40ecUBo) · Description · YouTube description only

### Offer an editable same-address choice.

Change shipping with linked billing, then unlink and verify independent edits.

**Boundary** — Gift and business orders may need distinct defaults.

[Baymard Institute](https://www.youtube.com/watch?v=azRnpRNjDpM) · Description · YouTube description only

### Explain necessary data collection beside the field.

Leave optional phone blank and verify successful continuation.

**Boundary** — Do not promise uses the service cannot guarantee.

[Baymard Institute](https://www.youtube.com/watch?v=VIv0ttaekHA) · Description · YouTube description only

### Surface supported provider validation errors beside the input.

Use provider test fixtures to distinguish incomplete from invalid input.

**Boundary** — A checksum cannot establish payment approval.

[Baymard Institute](https://www.youtube.com/watch?v=08WY7y678LI) · Description · YouTube description only

### Preserve paste and readable grouping in provider-supported fields.

Paste a sandbox number with spaces and edit a middle digit.

**Boundary** — Do not hardcode a single card length.

[Baymard Institute](https://www.youtube.com/watch?v=usU6PrWjaFo) · Description · YouTube description only

## cognition

### Break procedures into short, ordered actions and label prerequisites before use.

Ask someone to resume from step three and find the preceding prerequisite.

**Boundary** — Keep essential technical terms and define them where needed.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=BYRxF2yInfA) · Source text · WAI companion article and described transcript

## comparison

### Retain comparison choices across pages and align equivalent attributes by unit.

Add three items, switch pages and remove the middle one. Verify headings still align with values.

**Boundary** — Missing values need a distinct label from zero. Do not equate incompatible units.

[Baymard Institute](https://baymard.com/blog/product-listing-page-plp-ux) · Source text · B&Q cordless drills

## compatibility

### Separate the requested accessory from the host model. Show compatibility evidence or ask for the variant.

Seed two models using distinct connectors. Search for a charger, change the model and verify incompatible options lose their fit claim.

**Boundary** — Do not assert compatibility from a shared brand or incomplete device family.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=16) · Figure · 2014 report • page 16

## consent

### Display distinct purposes and destinations. Make dependencies clear and enforce the parent choice in effective preferences.

Deny the parent permission while a child preference was previously enabled. Reload on another device and inspect synthetic event logs. Ensure the child path cannot send data while the parent is disabled.

**Boundary** — A saved preference may be retained only where appropriate. Distinguish saved choices from effective permissions and avoid surprise reactivation.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2018/06/2018-06-27-deceived-by-design-final.pdf#page=17) · Figure · 2018 report • page 17

### Give both choices comparable visual weight, clear text and keyboard access. Explain functional consequences accurately.

Compare affirmative and negative choices in monochrome, at large text and with a screen reader. Confirm neither is styled as disabled and declining does not introduce extra steps.

**Boundary** — When a feature depends on access, explain the unavailable capability specifically. Avoid implying unrelated functionality will fail.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2018/06/2018-06-27-deceived-by-design-final.pdf#page=21) · Figure · 2018 report • page 21

### Put both decisions on the same surface, summarize the scope before asking and avoid treating navigation as agreement.

On first use, dismiss the request, use Back, then decline. Confirm optional processing never starts. Reopen settings and verify a reversible choice with no repeat prompt on every visit.

**Boundary** — If an explicit choice is required to use one feature, explain why and preserve access to unrelated features.

[Norwegian Consumer Council](https://storage02.forbrukerradet.no/media/2018/06/2018-06-27-deceived-by-design-final.pdf#page=23) · Figure · 2018 report • page 23

### Name the organization and purpose at opt-in. Distinguish one-brand and all-brand withdrawal using the same scope terms.

Opt into two of four synthetic brands. Revoke one and inspect all four states. Then revoke all and verify no campaign can reactivate a permission by importing an older list.

**Boundary** — Do not imply a wider scope than the service can enforce. Keep separately controlled organizations clearly identified.

[Deceptive Patterns](https://deceptive.design/enforcement/caloga-s-marketing-forms-and-four-brand-unsubscribe-system/) · Source text · Our analysis • sign-up and withdrawal

## dashboard

### Pair the current metric with its unit, active period and an appropriate comparison. Explain whether higher or lower is desirable.

Change from year to date to month to date. Verify comparison windows change with the active period and expose incomplete coverage.

**Boundary** — When there is no justified benchmark, identify the missing comparison instead of inventing a target.

[Stephen Few](https://nces.ed.gov/programs/slds/pdf/08_F_06.pdf#page=82) · Figure · PDF page 82, three YTD examples

### Reserve emphasis for exceptions and include a readable status beside each alert.

Remove color. Locate every exception and tell if the metric is above or below target. Recheck after sorting and filtering.

**Boundary** — If all items require attention, rank urgency using explicit values and severity labels.

[Stephen Few](https://nces.ed.gov/programs/slds/pdf/08_F_06.pdf#page=85) · Figure · PDF page 85, seven target bars

### When zooming into a chart, keep series identities stable, expose new scale bounds and provide a way back to the overview.

Select two weeks in a quarter. Check date boundaries, labels and values against the originals. Return to the quarter without losing filters.

**Boundary** — When comparing panels on a common scale, preserve synchronized axes or mark independent scales clearly.

[Stephen Few](https://nces.ed.gov/programs/slds/pdf/08_F_06.pdf#page=92) · Figure · PDF pages 92–94

### Update scale, data and timestamp as a coherent snapshot. Identify pending results.

Change from an hour to a month on a slow connection. Delay one dependent series. Verify old samples never acquire the new axis.

**Boundary** — Remove old values when permissions or data ownership change.

[harisrozajac](https://github.com/grafana/grafana/issues/129594) · Source text · Why is this needed

### Distinguish a live rolling period from a fixed incident window when copying links.

Share a fixed fifteen-minute window and a relative last-fifteen-minutes link. Open both an hour later and compare timestamps.

**Boundary** — A fixed interval does not freeze underlying records. Explain when values may be corrected later.

[Grafana](https://grafana.com/docs/grafana/latest/dashboards/use-dashboards/) · Source text · Control the time range using a URL

### Emphasize the relevant data series without removing units, context or comparison labels.

Select a series, then clear the choice. Verify axis units, comparison range, accessible values and full recovery of other series.

**Boundary** — Exploratory dashboards need room to change focus without prescribing a conclusion.

[storytelling with data](https://www.youtube.com/watch?v=Hfx1X9WSGYQ) · Description · YouTube description only · Chapters 05:51 and 14:16

## disclosure

### Summarize nondefault hidden settings next to the disclosure.

Set an advanced filter, collapse it, and find the cause of excluded results.

**Boundary** — Keep price, privacy and consequential defaults visible.

[NNgroup](https://www.youtube.com/watch?v=qlKWPNgPjmw) · Description · Author description only

## editor

### Specify how a rectangular clipboard maps to multiple selections. Preserve order and group one paste into one undo step.

Place three cursors in reverse order. Paste three distinct rows and inspect document order. Repeat with two cursors, then undo.

**Boundary** — Use the host editor’s paste policy. Plain text fields should retain native clipboard behavior.

[Visual Studio Code](https://code.visualstudio.com/docs/editing/codebasics) · Source text · Paste a column selection

## edits

### Include layout positions in dirty-state checks. Mark saved only after the intended revision is acknowledged.

Move a panel, save and reload. Move it again while a save is pending and verify the second move stays unsaved.

**Boundary** — Show read-only layouts as locked, or explicitly label private temporary arrangements.

[tchameroy](https://github.com/grafana/grafana/issues/106276) · Source text · What happened

## empty

### Put the relevant next step in the empty region and retain useful context.

Compare a new account, zero matches and a failed request. Each should suggest a different action.

**Boundary** — Hide irrelevant tools if a first-time user has nothing to search.

[Appcues · Jane Portman](https://www.youtube.com/watch?v=uMCw7yvRk3c) · Video frame · 15:00 and 20:52–23:31

### Choose a recovery action from the true cause.

Revoke access with a filter active. Confirm stale data disappears and Clear filters does not masquerade as recovery.

**Boundary** — Avoid exposing whether a restricted record exists.

[IBM Carbon](https://carbondesignsystem.com/patterns/empty-states-pattern/) · Source text · First use, user action and error management

## facets

### Combine interchangeable options within one facet with OR and constrain distinct facets with AND.

Select medium or high rise plus blue. Verify both rises appear and no other color qualifies. Remove medium alone.

**Boundary** — Requirements such as must contain all ingredients may need explicit AND semantics.

[Baymard Institute](https://baymard.com/research-articles/allow-applying-of-multiple-filter-values) · Source text · Bonprix rise filter

### Keep applied criteria visible outside the drawer. Separate pending edits from committed state.

Choose three filters, cancel a fourth, then remove one chip. Reopen and verify result count and checkbox states.

**Boundary** — Live filtering needs no separate commit step when changes have already taken effect.

[Baymard Institute](https://baymard.com/blog/ecommerce-filter-ui) · Source text · Mobile removable chips

### Explain specialist terms beside options.

Open an explanation by touch and keyboard without toggling the filter.

**Boundary** — Use plain labels when a definition is unnecessary.

[Baymard Institute](https://www.youtube.com/watch?v=230zuzq2GT4) · Description · YouTube description only

### Choose facets based on available product attributes.

Check that a color and size combination exists for the same purchasable variant.

**Boundary** — Omit meaningless facets.

[Baymard Institute](https://www.youtube.com/watch?v=hRwWKbCWa1o) · Description · YouTube description only

### Offer an editable summary outside the panel.

Remove one criterion and check that panel and listing agree.

**Boundary** — Avoid redundant summaries alongside always-visible controls.

[Baymard Institute](https://www.youtube.com/watch?v=JY3tK5qW6WE) · Description · YouTube description only

### Keep less common filters reachable at narrow widths.

At high zoom, reach the last filter and reset it.

**Boundary** — Small sets can remain inline.

[Baymard Institute](https://www.youtube.com/watch?v=n35Q-1QfswA) · Description · YouTube description only

### Represent alternative values as multi-select where appropriate.

Choose two acceptable brands and verify neither displaces the other.

**Boundary** — Exclusive options need an explicit single choice.

[Baymard Institute](https://www.youtube.com/watch?v=pkXDS_bZs1Y) · Description · YouTube description only

### Pair shape filters with labeled pictures.

Select a style by image and confirm its text label in active filters.

**Boundary** — Keep a nonvisual alternative.

[Baymard Institute](https://www.youtube.com/watch?v=v053HVXz1Q4) · Description · YouTube description only

### Expose size early when fit determines eligibility.

Filter by size and inspect whether results are available in that size.

**Boundary** — Distinguish available now from backorder.

[Baymard Institute](https://www.youtube.com/watch?v=8rLe_J34BrU) · Description · YouTube description only

### Label size system and units at selection time.

Switch between regional sizes and verify interpretation of numeric values.

**Boundary** — Avoid invented conversions when no reliable chart exists.

[Baymard Institute](https://www.youtube.com/watch?v=A_qywbIv1RY) · Description · YouTube description only

## focus

### Reserve space around sticky UI when revealing keyboard focus.

Tab and reverse-tab through a short viewport with a cookie banner and sticky footer. Verify each target remains visible.

**Boundary** — Full visibility is a stronger product target than the WCAG minimum, which addresses complete obscuration.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) · Source text · Examples • sticky header and footer

## gallery

### Provide a single-pointer alternative such as previous and next buttons for a draggable carousel.

At phone width navigate both directions using taps without swiping. Verify slide index, focus and boundary state.

**Boundary** — Keyboard support alone does not solve the pointer requirement. Essential dragging and unmodified browser behavior have exceptions.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) · Figure · Intent • draggable carousel figure

### Show what each measurement spans with legible labels and an equivalent text specification.

At 360px distinguish lamp height from shade width. Change size variant and compare diagram against text.

**Boundary** — When dimensions vary by configuration, do not reuse a misleading fixed diagram.

[Baymard Institute](https://baymard.com/research-articles/dimensions-measurements-product-size-image) · Source text · Lamps Plus mobile example

### Link the pictured products and variants from the image area.

Open a pictured lamp, then return to the original collection.

**Boundary** — Label discontinued products and distinguish substitutes.

[Baymard Institute](https://www.youtube.com/watch?v=IJxzFZFjLoQ) · Description · YouTube description only

### Serve a genuinely higher-detail zoom source.

Inspect stitching on mobile and close zoom without losing position.

**Boundary** — Do not interpolate missing product detail.

[Baymard Institute](https://www.youtube.com/watch?v=vSmoZm4fK_g) · Description · YouTube description only

## labels

### Keep spoken commands aligned with visible action names and current state.

After switching language check that the displayed Cancel name is in the computed name and activate it by speech.

**Boundary** — A speech command can also fail at the platform level. Inspect semantics before diagnosing.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=7RHG_XiQ0ck) · Video frame · 0:30 · plus WAI script

### For visible text labels keep that text intact in the accessible name. Name symbolic controls by function.

Inspect names in the accessibility tree. Check Bold is called Bold and a visible Save draft command retains those words.

**Boundary** — A glyph used as an icon need not be spoken as its literal character. Localize the function.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/label-in-name.html) · Figure · Symbolic text characters • editor toolbar

### Group repeated controls using meaningful legends and unique IDs.

Explore both City fields with assistive technology and confirm that the active address is identifiable.

**Boundary** — Avoid verbose repeated legends. Each label still needs to work independently.

[W3C WAI](https://www.w3.org/WAI/tutorials/forms/grouping/) · Source text · Related fields

## locale

### Seed language from user preferences. Keep country, currency and time zone independently editable where supported.

Open in German, select Switzerland and confirm that language switching does not silently change currency, cart or delivery region.

**Boundary** — A store may have fixed regional prices. Explain market restrictions and confirm any repricing.

[W3C Internationalization](https://www.w3.org/International/questions/qa-accept-lang-locales) · Source text · Answer • limits of browser language

### Honor explicit language changes across navigation. Preserve the equivalent page, active step and entered values where feasible.

Start a Spanish form, choose English, follow two internal links and return. Check language, answers and available translations.

**Boundary** — If a translation is missing, explain the fallback and keep a route back to the chosen language.

[W3C Internationalization](https://www.w3.org/International/questions/qa-site-conneg) · Source text · Overriding the language negotiation

## memory

### Carry known values forward with a clear edit path.

Change an earlier answer and check dependent fields again.

**Boundary** — Avoid carrying sensitive values between users.

[NNgroup](https://www.youtube.com/watch?v=OgwlV-vQNYk) · Description · Author description only

## menu

### Use a short hover intent delay for pointer entry and preserve the path to the open submenu.

Cross several categories quickly. Pause on one, then move diagonally into its submenu. Check click and keyboard opening separately.

**Boundary** — Do not impose a hover delay on tap, click or keyboard activation.

[Baymard Institute](https://baymard.com/research-articles/dropdown-menu-flickering-issue) · Source text · Newegg hover behavior

### Use hover intent before opening menu panels.

Move across several categories toward search without triggering a cascade.

**Boundary** — Allow immediate keyboard activation.

[Baymard Institute](https://www.youtube.com/watch?v=zwqYuiQLn-w) · Description · YouTube description only

## mobile

### Keep pointer, touch and keyboard usable together without resetting work.

Touch a field, type using a hardware keyboard, then choose a suggestion by mouse. Check no lost query or duplicate selection.

**Boundary** — This is WCAG AAA guidance. Essential and security restrictions can apply.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/concurrent-input-mechanisms.html) · Source text · Intent • switching input mechanisms

## motion

### Use transitions to show where an object went. Retain an alternative cue.

Move a card with reduced motion and verify destination and focus.

**Boundary** — Do not require waiting for an animation before the next input.

[JSConf](https://www.youtube.com/watch?v=HaD5z2KqcGk) · Description · Author description only

### Review the same trigger in its different modes.

Use Space on a player, then a focused button and then a text field. Only the relevant action fires.

**Boundary** — Honor native input bindings.

[UX Intelligence](https://www.youtube.com/watch?v=cKee0L0FM1Q) · Description · Author chapter list · 0:54–2:20

## names

### Support single, multiword and punctuated names. Preserve casing and script. Ask separately for pronunciation if the workflow needs it.

Save a one-letter name, a mononym and a compound name with an apostrophe. Verify exact display after reopening and export.

**Boundary** — Structured document matching can require explicit parts. Do not derive them by splitting at a space.

[W3C Internationalization](https://www.w3.org/International/questions/qa-personal-names) · Source text · Implications for field design and character support

### Use appropriate autofill tokens, avoid forced honorifics, and allow a name to be corrected without recreating the account.

Autofill a name, change it, reload and check subsequent greetings. Verify that no title or middle name was silently added.

**Boundary** — Keep verified identity attributes separate from an editable display name where verification is required.

[GOV.UK Design System](https://design-system.service.gov.uk/patterns/names/) · Source text · Do not spellcheck names, titles and name changes

## navigation

### Keep each tab’s drill-down and filters independent.

Filter rides, open a route, switch to saved items, then return. Back should lead to the same map and filters.

**Boundary** — Reset private state when the account changes.

[Apple Developer](https://www.youtube.com/watch?v=Kd02qR_LyA0) · Video frame · 4:05 · Overview, plus transcript on tabs

### Make site scope and location visible when similar navigation appears across several workspaces.

Switch workspaces from a nested settings page. Check the heading, breadcrumb, link target and back navigation for scope consistency.

**Boundary** — If there is no equivalent destination, land at a named parent and explain the change.

[UX Healthcare](https://www.youtube.com/watch?v=ONJTTT1nv5g) · Description · YouTube description only · Description, complex navigation examples

### Indicate the current branch and page.

Deep link to a subcategory and reopen navigation. Verify its ancestry.

**Boundary** — Use a canonical path when items have multiple parents.

[Baymard Institute](https://www.youtube.com/watch?v=Y72ywu8SbnI) · Description · YouTube description only

### Provide direct shipping and returns links.

Navigate from product footer to current market policy and back.

**Boundary** — On infinite lists provide another reachable route.

[Baymard Institute](https://www.youtube.com/watch?v=B6LxFDAEwQk) · Description · YouTube description only

### Offer explicit country and language changes.

Change language while retaining market and product.

**Boundary** — Explain variant unavailability before changing cart contents.

[Baymard Institute](https://www.youtube.com/watch?v=do5Uq4jhSQA) · Description · YouTube description only

## notifications

### Offer one channel-wide control beside individual topic preferences. Label the scope of every confirmation.

Disable all optional email while retaining push. Add a new topic and simulate email and push delivery. Verify the master email choice still applies and push preferences survive.

**Boundary** — Preserve a route for required service notices and explain which messages remain.

[Deceptive Patterns](https://bunny.deceptive.design/articles/nextdoor-tedious-notification-settings/) · Source text · Tip Line report • October 2023

### Batch low-priority updates and expose notification preferences.

Mute one thread and verify unrelated subscriptions remain active.

**Boundary** — Reserve time-sensitive alerts for situations where delay matters.

[UX Intelligence](https://www.youtube.com/watch?v=J1ph3xt9xYE) · Description · Author description only

## onboarding

### Use a short path to a first meaningful result.

Complete a task elsewhere and reopen setup. Check the recorded state.

**Boundary** — Skip checklists for single obvious actions.

[Appcues · Yaakov Carno](https://www.youtube.com/watch?v=KsOcx9LEvpM) · Description · Author description only

## otp

### Treat the code as one value. Support pasting a full code into the segmented control.

Paste 012345, replace it with a second code, and confirm the exact latest value reaches verification once.

**Boundary** — Apply the issuer’s length and alphabet. Authentication may use a different accessible method.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) · Figure · Two-factor authentication systems • segmented verification code

## outcome

### Echo the requested operation and target before a slow write completes. Distinguish acceptance from completion.

Submit a rename under latency, then return an error. Expect a pending label, original identity retained and a retry path with the attempted name.

**Boundary** — Instant, self-evident local edits can serve as their own acknowledgment.

[NNgroup](https://www.youtube.com/watch?v=cTtc90jCULU) · Description · YouTube description only · Description, interpreting commands

## plural

### Translate complete messages with named values and locale-specific plural rules keyed to the intended quantity.

Compare one and two millimeters over 24 hours in Spanish. Check that the amount controls agreement and that translators can reorder the values.

**Boundary** — Some languages have more than two categories. Use locale data for zero, fractions and multiple quantities.

[Apple Developer](https://developer.apple.com/videos/play/wwdc2022/10110/) · Source text · WWDC22 transcript • Spanish rainfall prediction

## pointer

### Use native click activation for ordinary actions. Avoid committing on pointer down.

Press Remove, slide away, release, then verify the row remains. Repeat with keyboard activation and verify exactly one removal.

**Boundary** — Some timing-sensitive tasks such as playing a piano key need the initial press.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html) · Source text · Up-Event activation or completion

## progress

### Separate activity from measurable work. Show processing after transfer if the file is not ready.

Delay server verification after the bytes reach 100%. Ensure success waits for verification.

**Boundary** — Use an indeterminate state when total work is unknown.

[NNgroup](https://www.youtube.com/watch?v=4GWqJEfzvmg) · Video frame · 1:03 and 2:25

### Label the current operation and change modes when reliable totals arrive.

Start without a total, receive 4 of 10, then fail. Verify progress stops and recovery appears.

**Boundary** — Use milestones for a user-driven wizard.

[IBM Carbon](https://carbondesignsystem.com/components/progress-bar/usage/) · Source text · Determinate and indeterminate variants

### Acknowledge input immediately and test variable delays.

Compare cached, delayed and stalled loads. Verify stale content is labeled and retry is safe.

**Boundary** — Treat timing thresholds as heuristics. Avoid flashing a loader for a cached result.

[NNgroup](https://www.youtube.com/watch?v=rDOVYO5aMSg) · Description · Author description only

### Indicate what is happening and show reliable progress when available.

Stall an export and verify the percentage does not advance on a timer.

**Boundary** — Never invent remaining time.

[NNgroup](https://www.youtube.com/watch?v=5NtCdD3M-jQ) · Description · Author description only

## purchase

### Show conditional shipping details near purchase.

Cross a threshold in both directions and verify the offer updates.

**Boundary** — Avoid promising eligibility when destination is unknown.

[Baymard Institute](https://www.youtube.com/watch?v=_q50nVix2Po) · Description · YouTube description only

### Group equivalent variants and expose swatches.

Select a swatch and verify the matching detail page and price.

**Boundary** — Distinct models may warrant separate results.

[Baymard Institute](https://www.youtube.com/watch?v=eoqWqntfPdQ) · Description · YouTube description only

### Offer trustworthy scale context alongside isolated product photos.

Compare a bag on a person with its listed dimensions.

**Boundary** — Avoid implying scale through an unrelated decorative prop.

[Baymard Institute](https://www.youtube.com/watch?v=vv74GmBXxHE) · Description · YouTube description only

## rating

### Make the entire row an accessible control with star level, count and state.

Select one star with keyboard, verify matching reviews, clear and check count. Try an empty bucket.

**Boundary** — If reviews cannot be filtered, omit the interactive cues.

[Baymard Institute](https://baymard.com/research-articles/user-ratings-distribution-summary) · Source text · Microsoft ratings chart

### Allow filtering by star bucket.

Tap the number and then the bar. Confirm identical filtering.

**Boundary** — Static aggregates without review text need no filter.

[Baymard Institute](https://www.youtube.com/watch?v=bNyE9z0jf_Y) · Description · YouTube description only

## recognition

### Show selected items during comparison.

Move from search to comparison and verify names and variants remain visible.

**Boundary** — Redact sensitive identifiers in shared views.

[NNgroup](https://www.youtube.com/watch?v=6glQPp6q4Jc) · Description · Author description only

## reflow

### Use flexible block heights and adequate line spacing. Check accents above and below text in the deployed font.

Render a two-line Thai action and adjacent error on a narrow phone. Verify no clipped marks or overlap after increasing text size.

**Boundary** — A universal percentage increase cannot predict the space needed across scripts, fonts and label lengths.

[W3C Internationalization](https://www.w3.org/International/articles/article-text-size) · Figure · Character and line height • Thai comparison

### Let labels and instructions wrap when users increase text spacing.

Increase spacing and text size at narrow width, then correct an inline error and submit.

**Boundary** — Keep genuinely two-dimensional diagrams separately navigable.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=rbiI65Jcz5s) · Source text · WAI companion article and described transcript

## rtl

### Classify assets by meaning. Mirror navigation arrows, keep fixed symbols intact, and adapt the arrangement of compound assets.

Compare Back, disclosure and checked lists in English and Arabic. Verify the list moves its markers to the leading edge while the ticks stay recognizable.

**Boundary** — Never flip a screenshot, logo or image containing writing indiscriminately.

[Apple Developer](https://developer.apple.com/videos/play/wwdc2017/248/) · Source text · WWDC17 transcript • three categories of images

## search

### If history is appropriate, preserve the scope of structured queries and offer removal.

Repeat a sender search, then clear history and switch accounts. Check suggestions again.

**Boundary** — Omit sensitive recents on shared devices. Clearing history must leave actual data intact.

[Apple Developer](https://www.youtube.com/watch?v=lx45sKEnZkU) · Video frame · 11:15 · Recent searches, plus official transcript

### Index model identifiers from specs and show the matched identifier near each result.

Copy a model number from specs, then paste it into search with and without its optional separator. The same item should lead.

**Boundary** — Keep meaningful suffixes and leading zeros. Do not silently redirect a near match.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=5) · Figure · 2014 report • page 5

### Rank primary items ahead of incidental keyword matches and offer a category shortcut.

Seed 3 cameras and 50 cases. Search for camera, then camera case. Verify that the top product type changes.

**Boundary** — When only accessories exist, label that alternative explicitly.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=7) · Figure · 2014 report • page 7

### Treat a problem phrase as a unit. Offer clearly related categories when a literal match fails.

Search for squeaky door in a hardware catalog with hinges, lubricants and door mats. Ensure mats do not dominate.

**Boundary** — Use vetted intent mappings. Do not infer medical diagnoses.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=8) · Figure · 2014 report • page 8

### Recognize policy and help requests in the catalog search box. Surface the canonical help page.

Try return policy and shipping time, then Back from the help result. Verify the search remains intact.

**Boundary** — Only display a policy summary if it matches the current market and terms.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=10) · Figure · 2014 report • page 10

### Expose query-derived attributes as editable filters, keeping the category when one is removed.

Search manual espresso machine, clear manual, reload and use Back. Check counts, scoped query and visible selections together.

**Boundary** — Never silently apply an ambiguous attribute.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=12) · Figure · 2014 report • page 12

### Map occasion or season to curated tags and offer an explicit broader category if the combination fails.

Search spring jacket with no spring stock. Offer all jackets while preserving the original query.

**Boundary** — Avoid guessing season based on the calendar or user location.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=14) · Figure · 2014 report • page 14

### Make any interpretation of subjective language explicit and adjustable.

Search highly rated kettles. Verify minimum review thresholds and the distinction between unrated and low rated.

**Boundary** — Do not claim product quality based on stars alone.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=18) · Figure · 2014 report • page 18

### When scope is ambiguous, offer category refinements alongside a way to search the whole store.

Start in action figures and enter adventure. Verify the selected scope is visible, removable and preserved on Back.

**Boundary** — Do not invisibly constrain a global search to a prior page.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=22) · Figure · 2014 report • page 22

### Present parsed product, size and color separately so users can correct one part of a sentence.

Search red shoes in size 7.5. Verify the decimal survives parsing and a single variant meets both attributes.

**Boundary** — Disclose unsupported constraints instead of implying an exact match.

[Baymard Institute](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=24) · Figure · 2014 report • page 24

### Preserve the failed query while offering broader links based on known tokens.

Use a real brand with an invented model. Follow the suggested brand, then go Back to the editable original search.

**Boundary** — Do not represent recommendations as exact results.

[Baymard Institute](https://baymard.com/research-articles/no-results-page) · Source text · Crate & Barrel related searches

### Keep the query editable and offer relevant alternatives.

Try an unknown model, correct one digit and resubmit.

**Boundary** — Separate service failure from no matches.

[Baymard Institute](https://www.youtube.com/watch?v=1n4gu4B-AxU) · Description · YouTube description only

## shortcuts

### Bind F to the focused viewer and offer a visible fullscreen action.

In two viewers where F is free, focus the second and toggle it. Verify no toggle from a nested annotation input, an editable descendant or outside both viewers.

**Boundary** — Honor existing frame-selection commands. Global character shortcuts need an off or remapping mechanism.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html) · Source text · SC 2.1.4 · Active only on focus

### Expose frequent actions through a visible control and an equivalent shortcut. Let users discover its binding there.

Use the button, then the shortcut on the same selection. Compare scope, history and feedback.

**Boundary** — Respect text editing, browser bindings and platform conventions.

[NNgroup](https://www.youtube.com/watch?v=rhodJdOnzfs) · Description · YouTube description only · Description, shortcuts and quick actions

### Let users find the same command by name, learn its shortcut and see whether it applies to a selection.

Select two items, find the edit command, cancel, then reopen and execute. Verify cancellation preserved both and one operation affects both eligible items.

**Boundary** — Explain excluded locked objects. Never silently edit a hidden selection.

[Figma](https://www.youtube.com/watch?v=F95Hqq_s0jE) · Description · YouTube description only · Chapters 1:17, 11:53 and 45:40

### Detect binding conflicts across commands and let users inspect the affected action before reassignment.

Assign two commands the same binding. Cancel reassignment and verify only the original runs. Then reassign and test again.

**Boundary** — Distinct focus contexts may intentionally reuse a binding. Explain that scope.

[Raycast](https://www.youtube.com/watch?v=G7_7F_FBqQE) · Description · YouTube description only · Chapters 1:24, 1:38 and 2:23

## spatial

### Highlight the actionable object before commitment. Make adjacent targets individually identifiable.

Move between two adjacent objects and confirm the target indicated is the one acted on.

**Boundary** — Gaze conventions are platform specific. A desktop hover must never commit an action.

[Apple Developer](https://www.youtube.com/watch?v=9QcD2pGLwzg) · Source text · WWDC24 transcript · hover effects

## submit

### Differentiate focus, pressed, busy and unavailable states.

Submit twice while a request is pending, then fail it. Verify a single request and an available retry.

**Boundary** — Do not freeze unrelated controls.

[NNgroup](https://www.youtube.com/watch?v=3xfagjg5iRA) · Description · Author description only

## subscription

### Show commitment length, billing cadence, renewal and exit terms beside the plan selection and final action.

Switch between monthly and annual-paid-monthly plans with the same introductory price. Verify the summary, accessible name and checkout review update. Simulate an early exit and reconcile the charge with the disclosed terms.

**Boundary** — If the amount depends on timing, show the calculation and a dated example rather than an invented fixed fee.

[Deceptive Patterns](https://deceptive.design/enforcement/united-states-v-adobe-inc-maninder-sawhney-and-david-wadhwani/) · Source text · Our analysis • annual plans

### Separate offer details from enrollment. State current membership explicitly and provide a purchase path without membership.

Start as a nonmember. Expand offer terms, collapse, use Back, then purchase normally in a sandbox. Verify no trial, billing mandate or subscription event was created.

**Boundary** — A member may already have benefits. Display those as existing entitlements with a separate manage link.

[Deceptive Patterns](https://deceptive.design/articles/amazon-deceptive-prime-opt-in-at-checkout/) · Source text · Tip Line report • October 2023

## suggestions

### Keep the entered string intact when previewing a possible completion.

Type a prefix and move through three suggestions. Escape should restore the original entry and caret.

**Boundary** — Do not claim a user already typed a suggested suffix.

[NNgroup](https://www.youtube.com/watch?v=7XpQVWaTO2s) · Video frame · 0:54–1:05 · plus video description

### Differentiate the term from the category visually and in accessible names.

Select coffee under food using arrows and Enter. Confirm food scope, remove it and recover appliances.

**Boundary** — Offer unscoped search for ambiguous requests.

[Baymard Institute](https://baymard.com/research-articles/search-scope) · Source text · Williams Sonoma autocomplete

### Give each scope a distinct accessible name.

Try the same word under two categories and compare destination headings.

**Boundary** — Keep a global option.

[Baymard Institute](https://www.youtube.com/watch?v=zhnCDC-vPSs) · Description · YouTube description only

## table

### Set document direction semantically. Let inherited table direction establish column flow unless the data calls for a local override.

Switch an Arabic table to English and sort the first logical column. Confirm body, header, sticky columns and sort target still agree.

**Boundary** — A table with a fixed external reading order may require its own direction. Avoid reversing arrays and layout together.

[W3C Internationalization](https://www.w3.org/International/questions/qa-html-dir) · Figure · Working with tables • direction comparison

## targets

### Prefer targets of at least 24 × 24 CSS px. For the spacing exception, center a 24 px diameter circle on each undersized bounding box and check clearance from other targets and undersized circles.

Inspect hit boxes at narrow width, after wrapping and at both edges of an image action. Check vertical spacing as well as horizontal.

**Boundary** — WCAG 2.5.8 also covers equivalent alternatives, inline text, unmodified user agent controls and essential presentations. The minimum is not an optimum.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) · Figure · Spacing • toolbar, two rows of buttons, adjoining image and zoom control

### Make the logical target cover the whole visible control including padding.

Tap near each edge of adjacent choices and check that no neighboring action fires.

**Boundary** — Do not put a second interactive target inside an enlarged link.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=CzfKB3PuuIY) · Source text · WAI companion article and described transcript

## timezone

### For recurring local appointments preserve the local clock time and region identifier. Show the scheduling zone where users edit recurrence.

Schedule weekly 09:00 America/New_York meetings across a clock change. Verify the New York hour stays fixed while UTC changes.

**Boundary** — An event defined by a fixed instant uses a different contract. The source is draft explanatory guidance.

[W3C Internationalization](https://www.w3.org/TR/timezone/) · Source text · Draft note • 3.3 daylight saving and time zone identifiers

### Flag nonexistent times and offer valid alternatives. For repeated times show distinguishable offsets or an explicit scheduling policy before commitment.

Try 02:30 on 10 March 2024 and 01:30 on 3 November 2024 in America/New_York. Check the missing slot and both distinct autumn instants through confirmation.

**Boundary** — For an unambiguous timestamp preserve the instant. Use equivalent supported date libraries where Temporal is unavailable.

[MDN contributors](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime) · Source text · Ambiguity and gaps from local time to UTC time

## triage

### Explain what wakes a snoozed item and provide a way to locate it while deferred.

Snooze until tomorrow, add a relevant reply and trigger the scheduled wake later. Verify only one active copy remains.

**Boundary** — Distinguish a strict mute from a reminder that can wake early.

[Linear](https://linear.app/docs/triage) · Source text · Issue actions, Snooze

### Use a single issue identity across source threads and filtered worklists. Keep a path back to the resolved item.

Resolve a simulated ticket from a filtered queue. Verify it leaves that queue but its direct link resolves to the completed item.

**Boundary** — Only relay status into spaces authorized to see it.

[Linear](https://www.youtube.com/watch?v=PvHL2QZ3GFM) · Description · YouTube description only · Chapters 02:41 and 04:03

## undo

### Keep text edits and file operations distinguishable. Name the file and operation before a destructive reversal.

Create a file, type, undo once and verify the file remains. Check recovery before reversing creation.

**Boundary** — Avoid interrupting ordinary text Undo with confirmation dialogs.

[daggerateis](https://github.com/microsoft/vscode/issues/291788) · Source text · Bug report

### Give each user-initiated block reversion its own undo boundary.

Revert A, type a note and revert B. Undo once and expect only B restored. Redo once and verify A and the note remain.

**Boundary** — An explicit revert-all operation can use a single boundary.

[thefasquelle](https://github.com/microsoft/vscode/issues/269083) · Source text · Diff editor example

### Separate conversation deletion from workspace rollback. Preview affected files and protect subsequent edits.

Accept a suggestion, edit that line by hand, then remove the chat. Verify the manual edit survives. For rollback, require conflict resolution.

**Boundary** — An explicit restore-to-checkpoint action may replace later work if its scope is clear and recoverable.

[HAMTR14](https://github.com/microsoft/vscode/issues/255850) · Source text · Steps 1–5

### Label recovery with the specific change and make it reachable without memorizing a gesture.

Perform two edits in different contexts. Check which edit each visible Undo will reverse and verify it using the keyboard.

**Boundary** — A cancellation window can expire. After expiry offer only recovery paths that actually exist.

[Nielsen Norman Group](https://www.nngroup.com/articles/user-control-and-freedom/) · Source text · Ensure Undo Is Discoverable

### Make the exit distinguish dismissing a view from reversing a change.

Close a pending job panel and verify whether work continues as advertised.

**Boundary** — Do not label a close action Cancel if it leaves a job running.

[NNgroup](https://www.youtube.com/watch?v=MXuk-fdbr0A) · Description · Author description only

### Support the inverse of a mistaken Undo and indicate which edit it will restore.

Type, undo, redo and inspect content and selection. Undo again and make a fresh edit. Verify linear history clears stale Redo.

**Boundary** — Never automatically repeat an external transaction through editor history.

[Tarryn Lambert](https://www.youtube.com/watch?v=yarYa4tW7cE) · Description · YouTube description only · Description, undo and redo

## units

### Store value and unit together and format for the actual domain. Make the unit apparent next to both the input and its result.

Change locale while reviewing energy per serving. Verify label, decimal mark, conversion and serving count agree after save and reload.

**Boundary** — Use fixed mandated units where required. Locale changes must not reinterpret the stored quantity.

[Apple Developer](https://developer.apple.com/videos/play/wwdc2021/10220/) · Source text · WWDC21 • 6:22 measurement formatting and energy

## unsubscribe

### Provide a working web fallback on the same device and a direct recovery path if the link is invalid.

Use an expired test link on a phone without the app. Request a replacement through the same channel, complete the action and verify suppression without installing software.

**Boundary** — Protect account-wide settings with suitable verification. Do not expose identity or other subscriptions through a damaged link.

[Deceptive Patterns](https://bunny.deceptive.design/enforcement/estonian-dpa-broken-email-opt-out-redirected-subscribers-to-an-app/) · Source text · Our analysis • email to app

### Apply the advertised opt-out scope to every relevant delivery route. Confirm only after durable storage.

Seed two profiles for a single recipient within the same mailing scope. Unsubscribe through one, replay the request and simulate a queued campaign. Verify suppression for both records and a stable confirmation.

**Boundary** — Do not merge unrelated identities or reveal linked profiles. Separate transactional notices from marketing.

[Deceptive Patterns](https://bunny.deceptive.design/enforcement/estonian-dpa-unsubscribe-confirmation-did-not-stop-marketing-across-customer-profiles/) · Source text · Our analysis • multiple profiles

### Keep unsubscribe links recognizable when email clients override colors, remove images or strip layout styles.

Inspect the rendered footer in light and dark modes with images blocked. Navigate by keyboard, check link contrast and focus, then follow the plain-text alternative to the same scope.

**Boundary** — Do not rely on colored backgrounds or images for the sole exit. The original post was linked by the archive but could not be opened independently.

[Deceptive Patterns](https://deceptive.design/articles/moonpig-email-hides-the-unsubscribe-link-using-black-text-on-a-black-background/) · Source text · Hall of Shame • @nurodev via Twitter, August 2022

## validation

### Confirm completed submissions and explain recoverable failures in user terms.

Submit a malformed date, correct it, then check the form yields exactly one recognizable result.

**Boundary** — Show a pending or unknown state until the outcome is confirmed.

[W3C Web Accessibility Initiative](https://www.youtube.com/watch?v=E1fEv4Vpexg) · Video frame · 0:26–0:33 · plus WAI script

### Defer error display until meaningful input or submission, then clear resolved errors promptly.

Focus an untouched email field, type a partial address, blur and correct it. A delayed error must not override the corrected value.

**Boundary** — Immediate hints are appropriate for format requirements when distinct from failure messages.

[Baymard Institute](https://baymard.com/research-articles/inline-form-validation) · Source text · Build.com email focus

### Give each summary item a working focus destination with matching inline feedback.

Submit a valid day and year but invalid month. Activate the summary link and type the correction without tabbing.

**Boundary** — If the problem is the whole date and no one part is identifiable, target the first part.

[GOV.UK Design System](https://design-system.service.gov.uk/components/error-summary/) · Source text · Linking from the error summary to each answer

### Delay format errors while input is plausibly incomplete. Remove stale errors once corrected.

Type a partial date, pause, then leave the field. Correct it and try submitting directly with Enter.

**Boundary** — Useful live progress such as a character count can update as users type.

[W3C WAI](https://www.w3.org/WAI/tutorials/forms/notifications/) · Source text · On focus change

## wizard

### Preserve earlier answers and reopen only affected branches, then return to review.

Change pickup to delivery. Request an address, keep contact details, then verify the final payload excludes the old pickup location.

**Boundary** — Recheck dependent prices or availability before a final commitment.

[GOV.UK Design System](https://design-system.service.gov.uk/patterns/check-answers/) · Source text · Let users go back and change their answers

### Start with one coherent decision per step. Keep a clear previous-step route.

Back up one step and verify that the prior answer is selected and editable.

**Boundary** — Group tightly coupled fields when separating them adds effort.

[GOV.UK Design System](https://design-system.service.gov.uk/patterns/question-pages/) · Source text · Start by asking one question per page

### Offer a clear way to reuse prior entries, with editable alternatives.

Choose billing same as shipping, unset it, enter a different address, and ensure the shipping address is unchanged.

**Boundary** — Re-entry can be essential, necessary for security, or needed when the original data is no longer valid.

[W3C WAI](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) · Source text · Intent • available to select

## workflow-map

### For a shared workflow map, name bottlenecks in familiar terms and expose supporting detail on demand.

Ask a newcomer to find the blocked stage without knowing internal acronyms, then open its underlying events.

**Boundary** — Retain exact technical codes for operators who need to search or copy them.

[NNgroup](https://www.youtube.com/watch?v=As6P-mq7sKU) · Description · YouTube description only · Chapters 1:26, 2:17 and 2:56

## zoom

### Define where zoom anchors when a viewing ray barely intersects the ground. Bound camera displacement.

Aim at the horizon and alternate wheel directions before and after orbiting. Look for jumps, flips or invalid positions.

**Boundary** — Use a stable fallback such as center zoom when no valid surface lies beneath the pointer.

[alessiocancian](https://github.com/mrdoob/three.js/issues/27110) · Source text · Map example reproduction

### Track pointer identities. Handle cancellation and lost capture, clearing stranded drag state and listeners.

Begin with a pen, simulate lost capture and move a mouse without buttons. Verify no orbit, then begin another drag.

**Boundary** — An unrelated pointer release must not cancel another valid active gesture.

[AlaricBaraou](https://github.com/mrdoob/three.js/issues/35003) · Source text · Gesture failure description

### For direct manipulation, distinguish moving the midpoint from changing finger separation. Offer visible controls.

Move both fingers together at fixed distance, then pinch around a fixed midpoint. Check pan and zoom independently.

**Boundary** — Respect platform gestures and scrolling outside the active viewer.

[smcllns](https://github.com/mrdoob/three.js/issues/11855) · Source text · Touch mapping proposal

### Define a home view with its pivot and magnification. Keep camera reset separate from scene edits.

Save a view, orbit, pan and zoom. Reset, then orbit again. Verify the original pivot and scale return and model edits remain.

**Boundary** — If a saved target has disappeared, fit available content and identify that fallback.

[Three.js](https://threejs.org/docs/pages/OrbitControls.html) · Source text · saveState, reset, target0, position0 and zoom0

### Keep keyboard and gizmo orientation changes consistent about the selected pivot.

Pan off center, choose a cardinal view in the gizmo and repeat with its binding. Compare orientation and focal point.

**Boundary** — Do not depend on a numeric keypad or capture keys while typing.

[CG Cookie](https://www.youtube.com/watch?v=i8wO5PEDO1c) · Description · YouTube description only · Description excerpt, viewport controls