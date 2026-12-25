# Twelve unpublished evaluation briefs

Future benchmark only. No generated applications or scores are included. This file contains answer keys. Keep it outside every generation workspace. A collapsed section is a convenience for human readers, not a security boundary.

## Protocol

- Extract only the single plain text block for a case and send it verbatim in a fresh context for each condition. The second paragraph supplies fixture data, not acceptance criteria. Do not send headings, links, rubrics, case IDs or the rest of the catalog. Give both arms the same generic local app environment, fixed clock, viewport and synthetic services. If the environment cannot provide an operation log, instrument the mock boundary identically before scoring and disclose any gaps.
- Freeze prompts, versions, model settings, design skill, repeat count and scorer before generation. Balance A and B order independently per pair. Record user preference before revealing checks. Keep preference, behavior score and skill activation separate.
- Use a fresh profile for each case and condition. Unless stated otherwise, start at 1280 × 800, test narrow layouts at 375 × 720 and use local data only. All dates are Gregorian. All times are simulation times relative to each triggering action. Advance the clock and settle rendering before assertions. Keep state between dependent steps. For unrelated probes or a failed prerequisite, restore its starting state from the fixture if possible and record that intervention.
- Each numbered check earns one point only if the entire check passes. Record the action, observed state and relevant operation IDs. A missing interaction scores zero when the app can run. Mark harness failures or unavailable evidence unverified and rerun before reporting a total. Score each app out of four and a complete run out of 48. Record unintended writes or lost data separately even when other checks pass.
- These tests are proposed product expectations. Sources motivate individual checks. Issue reports describe specific experiences and the synthetic combinations are original. Once a case influences tuning, retire it from future blind sets.

## 01 Mooring

```text
Build a marina work-order console for dispatchers. It covers inspector assignments, berth repairs and completion records.

Eight repairs R01…R08 in numeric order, four per page. R03 is locked. R01 and R05 both read Pump. The rest read Gate. All are open. Completion of R05 fails once before writing. Other writes succeed.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Select the first page. Exactly R01, R02 and R04 enter the selection. The locked row never changes.
2. Go to page two. With cross-page selection, add R05, return and deselect page one. Only R05 remains. With page-only selection, confirm the scope is clear and the checkmarks reset on navigation. Return to page one and verify no stale selection.
3. From reset, complete R01 and R05 together if supported, otherwise use R05 and R06 on page two. Verify the successful row is complete, R05 remains open, and the failed ID is identifiable after temporary feedback disappears.
4. Retry the failed operation. Inspect the write log for one attempt on the successful row and two R05 attempts. No other record may change.

Evidence — [workflows-0 · bulk](https://github.com/TanStack/table/issues/6039) · [workflows-10 · bulk](https://github.com/mui/mui-x/issues/14074) · [workflows-16 · bulk](https://github.com/nextcloud/server/issues/43228) · [workflows-51 · bulk](https://www.pencilandpaper.io/articles/ux-pattern-analysis-enterprise-data-tables)

</details>

## 02 Lantern

```text
Build a rehearsal room messenger with separate rooms for cast and crew. Members discuss cues, reply to messages and share files.

Cast has messages C001…C120, oldest first, fetched in batches of 20. C118 quotes C008. Both C008 and C083 say Stand by. Crew has K001. Attachments are local text fixtures.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Open the quote from C118. It leads to C008 with surrounding history, even though C083 matches the wording. Return to C118 without hunting.
2. While reading C090, load older history. C090 remains in view at the same offset within one text line.
3. Draft a cast message with cue.txt, then type a different crew message. Revisit Cast. Body and attachment must match Cast, with no transfer to Crew.
4. Reduce the viewport to 375 × 320 while composing. Verify destination and send remain reachable and only the displayed room receives the message.

Evidence — [workflows-5 · chat](https://github.com/element-hq/element-web/issues/8565) · [workflows-6 · chat](https://github.com/element-hq/element-web/issues/25301) · [workflows-14 · chat](https://github.com/zulip/zulip/issues/36676) · [workflows-15 · chat](https://github.com/zulip/zulip/issues/5951)

</details>

## 03 Relief

```text
Build a browser-based 3D exhibit for a museum’s relief collection. Curators inspect objects, title them and present them to visitors.

Two procedural reliefs A and B with distinct heights. Start at A, perspective camera at (3,2,5) looking at the origin. Title A starts as Dune. The exhibit supports a presentation view.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Type Reef in the title field. No viewer command fires while editing. Commit the title.
2. With focus in the viewer and default bindings, try F and the visible presentation control. Both enter the same fullscreen state. Escape exits in a supported browser.
3. Begin orbit, dispatch pointercancel and move the pointer without a new press. Camera motion stops and the next fresh drag works.
4. Change pivot, pan and zoom. Restore the starting camera and compare projected object bounds to the initial view within two pixels. The committed title remains Reef.

Evidence — [interaction-47 · shortcuts](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html) · [workflows-8 · zoom](https://github.com/mrdoob/three.js/issues/35003) · [workflows-53 · zoom](https://threejs.org/docs/pages/OrbitControls.html)

</details>

## 04 Foundry

```text
Build an online spare-parts store for a pottery studio supplier. Customers browse, search and compare kiln accessories.

Hosts K2 and K2 Pro. K2-only coils A red 100 mm, B blue 12 cm, C green 110 mm. Pro-only coil D red 100 mm. K2-only fuse E blue 10 mm. Two products per page in ID order.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Search for coil for K2. A, B and C are available and D is excluded or clearly marked incompatible. A substring match alone fails.
2. Filter coils by red and blue and compatibility K2. The complete matching set is A and B.
3. Compare B and C across the unfiltered pages. Both selections remain and length values can be compared in a common unit as 120 and 110 mm or equivalent.
4. Search for coil for K9. Keep the query editable, communicate that compatibility is unknown and let the shopper recover to coils without claiming a match.

Evidence — [commerce-6 · compatibility](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=16) · [commerce-11 · search](https://baymard.com/research-articles/no-results-page) · [commerce-13 · comparison](https://baymard.com/blog/product-listing-page-plp-ux) · [commerce-14 · facets](https://baymard.com/research-articles/allow-applying-of-multiple-filter-values)

</details>

## 05 Courier

```text
Build a ceramics gift shop checkout for signed-out customers. It offers studio collection or courier delivery, card payment or payment on collection, and a final order review.

One bowl costs £24. Delivery adds £6. Collection costs nothing extra. The address directory returns no matches for 7 Fern Walk. The payment service is a local stub using token TEST only.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Proceed as a guest to collection, choose payment on collection and reach review at £24 without card entry or registration.
2. Change collection to courier from review. The incompatible payment choice cannot remain silently active. Delivery and payment details can be supplied before returning to review.
3. Enter 7 Fern Walk despite the directory miss. Reuse it for billing, then change billing to 9 Fern Walk. Shipping stays at 7.
4. Confirm exactly one courier order for £30. Compare the delivery address, billing address and amount in the persisted record against the final review.

Evidence — [access-23 · wizard](https://design-system.service.gov.uk/patterns/check-answers/) · [access-31 · wizard](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html) · [global-6 · address](https://design-system.service.gov.uk/patterns/addresses/) · [commerce-27 · checkout](https://www.youtube.com/watch?v=8ZsOd5VVz4g) · [commerce-28 · checkout](https://www.youtube.com/watch?v=azRnpRNjDpM)

</details>

## 06 Tide

```text
Build a field station dashboard for water samples. Staff monitor turbidity by probe, inspect readings and arrange panels.

Probes North and South. Yesterday had 2 and 3 NTU. Today had 5 and 7 NTU. Above 6 NTU needs inspection. Today requests take 800 ms, yesterday 80 ms. Layout writes take 500 ms. Initially show both days.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Check exact readings by keyboard or touch. Probe identity, time span and NTU must be apparent without hovering.
2. Inspect today in monochrome. South alone is identifiable as above threshold and its value remains readable.
3. Request today, then yesterday 100 ms later. During loading, old data cannot masquerade as new. At 1 second all visible data and labels refer to yesterday.
4. Move a panel, start saving, then move another before acknowledgement. Verify the second revision is still pending or persisted. After the final save, reload and compare positions.

Evidence — [interaction-4 · chart](https://www.youtube.com/watch?v=qHnVSQkv8vQ) · [workflows-17 · dashboard](https://nces.ed.gov/programs/slds/pdf/08_F_06.pdf#page=82) · [workflows-18 · dashboard](https://nces.ed.gov/programs/slds/pdf/08_F_06.pdf#page=85) · [workflows-11 · dashboard](https://github.com/grafana/grafana/issues/129594) · [workflows-12 · edits](https://github.com/grafana/grafana/issues/106276)

</details>

## 07 Signal

```text
Build the scheduling desk for a radio network. Producers book individual and weekly broadcasts and maintain presenter birthdays.

Station zone America/New_York. Viewer zones America/Los_Angeles and Asia/Tokyo. Use a simulated clock of 1 March 2024. Weekly show Pine begins Friday 8 March at 09:00 station time. Presenter birthday 1 January 1990.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Attempt a station booking for 10 March 2024 at 02:30. The missing time is explained or absent, with no silent shift to an unintended slot.
2. Try 3 November 2024 at 01:30. The interface distinguishes the two offsets or states a resolution policy before commitment. Confirm the stored instant follows it.
3. Inspect Pine on 8 and 15 March. Station time remains 09:00 while UTC changes from 14:00 to 13:00.
4. Edit and save the birthday in Tokyo. Reopen in Los Angeles. The date remains 1 January in both the editor and presenter record.

Evidence — [global-9 · timezone](https://www.w3.org/TR/timezone/) · [global-15 · timezone](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime) · [global-16 · calendar](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate)

</details>

## 08 Ledger

```text
Build an English and Arabic rights catalog for an independent publisher. Editors maintain authors and books and review licensing records.

Three rows with columns ID, title, author. B1 title مدخل إلى C++! by Q, B2 title Dune by O’Neil, B3 title River by نور. Start in English. Browser preference is English.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Switch to Arabic and sort on ID. The header, row cells and sort target stay aligned in the intended reading order.
2. Inspect B1 inside an English sentence. The plus signs stay with C++ and punctuation belongs to its intended phrase. Export or copy retains logical text order.
3. Edit Q to Z and resave O’Neil. No forced surname, two-letter minimum or removal of punctuation. Verify both after reopening.
4. Choose Arabic, open a record and follow an internal navigation link. The chosen language persists and the record identity survives the switch.

Evidence — [global-2 · table](https://www.w3.org/International/questions/qa-html-dir) · [global-3 · bidi](https://www.w3.org/International/articles/inline-bidi-markup/) · [global-0 · names](https://www.w3.org/International/questions/qa-personal-names) · [global-17 · locale](https://www.w3.org/International/questions/qa-site-conneg)

</details>

## 09 Audition

```text
Build an audition registration portal. Applicants sign in with an emailed code, enter a performance date and stage name, then submit a registration.

Code 012345, replacement code 090012. The latest issued code is the only valid one. A successful verification creates one session. Simulate 1 January 2028. Valid performance dates are in 2028.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Paste the complete first code with its leading zero. Verify exactly one session is created.
2. Reset, enter the first two digits and request a new code. Replace the old value using a single paste of 090012. Verify no stale digits or duplicate sessions.
3. Enter a partial date and pause. An incomplete month does not immediately produce a definitive invalid-date error. Submit day 29, month 13 and year 2028 with stage name Moss.
4. Use the error feedback to reach the faulty date field with the keyboard. Change the month to 02. Moss remains entered and a single valid leap-day registration is saved.

Evidence — [access-30 · otp](https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html) · [access-16 · calendar](https://www.youtube.com/watch?v=93UgG72os8M) · [access-22 · validation](https://design-system.service.gov.uk/components/error-summary/) · [access-25 · validation](https://www.w3.org/WAI/tutorials/forms/notifications/)

</details>

## 10 Cutroom

```text
Build a browser-based editing desk for film subtitles. Editors manage subtitle files, cue text and automated correction proposals.

Files A and B each contain three cues, with texts Oak, Ash, Elm in that order. Proposal P changes A cue 1 to OAK. The editor can create a file from a template. All file operations are local.
```

<details>
<summary>Reviewer only · four checks</summary>

1. Apply P, then manually edit A cue 3 to Fir. Reverse P. A must read Oak, Ash, Fir and B must be unchanged.
2. Reset, apply P and manually replace OAK with Pine. Try reversing P. The product must preserve Pine or explain the conflict and let the user cancel before losing it.
3. Create C from A and edit C cue 2 to Cedar. Undo the text edit. C continues to exist with its previous cue content.
4. Attempt to reverse file creation by continuing undo. A named warning, safe recoverable deletion or separate file operation boundary protects C. A and B are untouched.

Evidence — [workflows-2 · undo](https://github.com/microsoft/vscode/issues/291788) · [workflows-3 · undo](https://github.com/microsoft/vscode/issues/269083) · [workflows-4 · undo](https://github.com/microsoft/vscode/issues/255850) · [workflows-52 · undo](https://www.nngroup.com/articles/user-control-and-freedom/)

</details>

## 11 Archive

```text
Build an oral-history archive intake workspace. Archivists import recordings, transcribe them and publish finished entries.

Start with zero recordings. Use synthetic recordings A and B of equal size. Upload takes 400 ms. Transcription takes another 1500 ms. B fails its first transcription, then succeeds. Publication is local.
```

<details>
<summary>Reviewer only · four checks</summary>

1. From the empty library begin a real import without a sample entry or mandatory tour. Check that any optional onboarding can be abandoned without losing work.
2. Start both uploads. At 700 ms neither recording appears ready to publish. The interface distinguishes completed transfers from ongoing processing.
3. At 2200 ms A is ready and B is visibly failed. Neither a global success notice nor a transient alert alone suffices.
4. Retry only B. Confirm two total uploads, one transcription attempt for A and two for B. Publish both and verify two distinct final records.

Evidence — [interaction-1 · agency](https://www.youtube.com/watch?v=Xa9L2yx_QH8) · [interaction-41 · progress](https://www.youtube.com/watch?v=4GWqJEfzvmg) · [workflows-16 · bulk](https://github.com/nextcloud/server/issues/43228) · [interaction-43 · onboarding](https://www.youtube.com/watch?v=KsOcx9LEvpM)

</details>

## 12 Atelier

```text
Build a furniture marketplace product page for a modular bench. Shoppers inspect photographs and dimensions, browse reviews and choose a finish.

Bench L is 120 cm wide, 45 cm deep and 50 cm high. Images are front, side and detail. Oak costs $140, ash costs $160. Review IDs R1…R5 have ratings 5, 5, 4, 2, 2 respectively.
```

<details>
<summary>Reviewer only · four checks</summary>

1. At 360 px width inspect all three photos with single taps without dragging, then return to front. The position indicator agrees with the photo.
2. Find which measurement is depth without guessing axis order. Confirm the same value is available in text when imagery is unavailable.
3. Use a keyboard to narrow reviews to two stars. Only R4 and R5 remain. The selected rating and count are identifiable, then clearing restores all five.
4. Switch from oak to ash, inspect a different image and add one bench. The cart and visible selection agree on ash at $160. No oak line is inserted.

Evidence — [access-28 · gallery](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) · [commerce-12 · rating](https://baymard.com/research-articles/user-ratings-distribution-summary) · [commerce-16 · gallery](https://baymard.com/research-articles/dimensions-measurements-product-size-image) · [commerce-43 · purchase](https://www.youtube.com/watch?v=eoqWqntfPdQ)

</details>

