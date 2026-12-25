# UX Instinct · Expert research atlas

Open [the searchable atlas](index.html) or [try three interactive comparisons](lab.html) after extracting the package. Both work offline. Only source links require internet access. The [topic guide](checks.md) and [machine-readable catalog](catalog.json) contain original proposed checks. [Twelve future benchmark briefs](holdout.md) have separate reviewer instructions. Keep the answer keys out of generation contexts.

## Recommendation

Start with a simple question when a user acts. **Which object did they mean, and what could change before the action finishes?** The most useful cases involved a mismatch between what looked selected and what the system would actually change.

| First changes to test | Decision and failure probe | Evidence |
| --- | --- | --- |
| Extend bulk actions | Compute header state by membership in eligible page IDs. Select four elsewhere and open a four-row page. For partial failure keep failed IDs reachable and retry those alone. Preserve the actual page policy. | [Table report](https://github.com/TanStack/table/issues/6039) and [batch failure](https://github.com/nextcloud/server/issues/43228) |
| Extend Undo | Distinguish reverting one AI action from rewinding an entire file. Preserve disjoint edits. Surface overlapping edits for review before replacing them. | [Editor report](https://github.com/microsoft/vscode/issues/255850) and [Apple’s agency chapter](https://www.youtube.com/watch?v=Xa9L2yx_QH8&t=112s) |
| Add empty-state guidance | First visit can offer a sample. Over-filtering should expose filters. Failed requests should retain safe input and allow retry. Access denial needs a permission path where appropriate. | [Jane Portman at 20:52](https://www.youtube.com/watch?v=uMCw7yvRk3c&t=1252s) and [Carbon](https://carbondesignsystem.com/patterns/empty-states-pattern/) |
| Extend checkout | Carry edits through review and label the actual commitment. Check keyboard submission and skipped intermediate buttons. | [Baymard at 0:49](https://www.youtube.com/watch?v=hqCnx8IAj5o&t=49s) |
| Extend store search | Separate item type from compatibility. A request for a charger for a laptop should return compatible chargers. Show uncertainty if compatibility is unknown. | [Baymard historical figure, page 16](https://assets.baymard.com/blog/ecommerce-search-query-types-449fdef76dc5caaaac8b59f22933731a.pdf#page=16) |
| Extend upload status | Finishing the transfer can start validation. Keep the operation pending until processing succeeds. Avoid a fabricated percentage for the second phase. | [NNgroup at 2:25](https://www.youtube.com/watch?v=4GWqJEfzvmg&t=145s) and [Carbon](https://carbondesignsystem.com/components/progress-bar/usage/) |
| Extend form correction | Explain the required format beside the problem, retain valid fields, and invalidate only dependent answers when going back. | [WAI at 0:26](https://www.youtube.com/watch?v=E1fEv4Vpexg&t=26s) and [GOV.UK review](https://design-system.service.gov.uk/patterns/check-answers/) |
| Preserve viewer conventions | Keep F local to a focused viewer with no competing binding. After pen input, cancellation or pointer loss, moving the mouse should not continue orbiting. | [WAI keyboard guidance](https://www.w3.org/WAI/WCAG22/Understanding/character-key-shortcuts.html) and [three.js report](https://github.com/mrdoob/three.js/issues/35003) |
| Add locale-specific tests | Keep a birthday date-only. For schedules, resolve nonexistent or repeated local times deliberately. Test mixed-script names in mirrored tables. | [Date-only values](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/PlainDate), [time zones](https://www.w3.org/TR/timezone/) and [W3C directionality](https://www.w3.org/International/questions/qa-html-dir) |
| Add cancellation checks | Confirm what ended, what access remains and whether renewal stopped. Refresh and verify state. Dismissing a promotion cannot silently cancel the cancellation. | [Consumer Council report](https://storage02.forbrukerradet.no/media/2021/01/2021-01-14-you-can-log-out-but-you-can-never-leave-final.pdf#page=23) |

## Evidence and limits

On 17 December 2026, three specialist agents and the main reviewer researched public YouTube talks, creator descriptions, official transcripts, product documentation, user reports, accessibility standards and design case studies. Searches covered commerce, productivity, interaction, accessibility, internationalization and consent. The set favors English-language web results. It is a purposive sample. No books, paid accounts or redistributed media were required.

- 223 distinct sources, counting YouTube IDs once and grouping page fragments of one document. Companion links are supplementary. 240 records include different examples in a single source.
- 145 YouTube videos comprise 13 with sampled frames, 4 more with companion text, 48 description or chapter records and 80 leads. A frame can be a slide, scene or product screen. A frame does not prove the control works. The catalog locator says what was seen.
- 29 additional records use visually inspected figures. The 70 source-text records include the four companion-text videos. The default view combines these with the 13 frames for 112 records across 95 sources. All 160 proposed checks include a boundary. The 48 summary-based checks need stronger corroboration before adoption.
- A historical screenshot describes that example at the time. Issue reports can concern resolved bugs. Neither establishes prevalence. No quantitative uplift, legal conclusion or product performance is inferred. A topic match only compares the exact ID with the 57-topic candidate. The 59 labels are indexing aids and overlap.
- Keep detailed tests on demand. Test the highest-risk changes in the existing topic first and add a new route only when its trigger is distinctive. The skill, previous A/B results and user votes remain unchanged. The three interactive comparisons are authored demonstrations. The twelve proposed evaluation briefs have not been run.

## Verification

The two HTML files were exercised in Edge at widths of 375 and 1280 pixels. Checks covered evidence and search filters, reset, pagination, opening the lab, selection mismatch, four empty states, partial Undo, horizontal overflow and page errors. All 48 reviewer citations were matched to catalog records. The ZIP was compared byte-for-byte with its six source files after compression. External URLs can change. No exhaustive availability check was run.
