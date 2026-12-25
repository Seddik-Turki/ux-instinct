# What to test and where the evidence stops

Use the relevant case after the first design pass. The studies below were reviewed at abstract level. The product manuals illustrate particular conventions. The tests are proposed applications of that evidence. They are not validated effect sizes or universal mandates.

## 1. Correction and review · validation, wizard, identity

A [controlled study with 65 participants](https://doi.org/10.1145/2556288.2557265) tested twenty form changes together. People completed the revised forms faster with fewer attempts. It cannot attribute the effect to one component. A [form navigation case study](https://doi.org/10.1145/2607023.2610272) highlights how separate steps hide related inputs. [Error summaries](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/error-summary/index.md) and [review-page guidance](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/patterns/check-answers/index.md) give concrete patterns.

Submit a form with a missing postcode and an invalid date. Follow each summary link with the keyboard. Open the right step before moving focus. Correct both without discarding valid input. On the review page change a choice that determines later questions. Ask only newly required questions and return to review. Check submitted values for obsolete hidden answers.

A [350-person survey across three contexts](https://doi.org/10.1145/3411764.3445742) found exclusion and discomfort with forced binary answers. If a product already asks about gender, test a skipped answer and an existing self-description through edit and save. Respect the service's purpose and data contract. Do not introduce another demographic question.

## 2. Shopping and consent · productdetail, consent

[Screen-reader shopping research](https://doi.org/10.1145/3663547.3746353) supports logical structure. [A study with 14 blind shoppers](https://doi.org/10.1145/3664639) found faster item exploration with a richer alternative interface. Neither study establishes a particular card layout. Follow existing headings to compare a property across variants. Verify price, availability and the selected option still refer to the same variant after a slow response.

[Cookie notice research](https://doi.org/10.1145/3641281) reports missing headings and failures of announcement. The [cookie banner pattern](https://github.com/alphagov/govuk-design-system/blob/9fb22bb3fcad80ddd2f66b0554f633a5c1a91531/src/components/cookie-banner/index.md) includes acceptance and rejection. Test refusal by keyboard and inspect actual optional storage after reload. Keep access to the next control when the banner disappears. Do not turn every notice into a focus trap.

## 3. Group chat · readstate, chat, notifications

[A group-chat study](https://doi.org/10.1145/3274465) explored how summaries and annotations support catching up. For an existing digest, jump to the actual message, then return without losing the reading position. Avoid adding a summary feature solely for this check.

[Reading policy](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/marking-messages-as-read.mdx), [mark unread from here](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/marking-messages-as-unread.mdx) and [receipt sharing](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/read-receipts.mdx) are separate decisions in Zulip. Test two rooms, one muted. A background fetch should not emit a receipt. Mark from a specific message in a filtered view and check that unrelated rooms are unaffected. Preserve the product's own unread semantics.

[A small preference study](https://doi.org/10.1145/3027063.3053160) suggests users can understand explicit delivery options. [Context research](https://doi.org/10.1145/2935334.2935347) cautions against equating conversation with unavailability. Check the mute scope and mentions exceptions using existing settings. Avoid inferring availability or collecting sensor data.

## 4. Undo and selection · historyscope, bulk

[Undo and erase episodes](https://doi.org/10.1145/1518701.1518804) helped uncover severe problems in a 35-person modeling study. In a synthetic session, replay the preceding gesture to distinguish a wrong mode from normal exploration. Avoid adding telemetry. [Regional undo](https://doi.org/10.1145/2207676.2208690) was studied on shared large surfaces. It motivates testing scope, not a universal viewport-based history rule.

For an editor with history, drag one object, change another independently, then undo. Inspect the affected IDs. In a [table with range selection](https://github.com/shopify/polaris/blob/3f7954ae42fabf26d63cee68c23ceebfd7ef0972/polaris.shopify.com/content/components/tables/index-table.mdx), try a forward and reverse range across a locked row, then reorder and repeat. Keep unrelated selections. A stale anchor must never include hidden records.

Match the keyboard contract of the widget. [W3C grid guidance](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/patterns/grid/grid-pattern.md) describes Shift+Space selecting the focused row. The [multiselect listbox pattern](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/patterns/listbox/listbox-pattern.md) offers an optional contiguous range. Preserve plain Space on checkboxes. Keep a native table native.

[Adobe Commerce](https://github.com/AdobeDocs/commerce-admin.en/blob/815ccfa06410a4fe611bb6f0d1681e95797f6289/help/getting-started/admin-actions-control.md) distinguishes all records from the current page. Test the promised scope. Select A, submit, then select B before completion. B must survive. If the toolbar advertises Escape, try it from the row and from a nested menu. Dismiss only the innermost active layer.

## 5. 3D controls · manipulation, media

[Input comparison in a docking task](https://doi.org/10.1145/3025453.3025863) found similar precision but different completion times. [Navigation styles](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Mouse_navigation.md) illustrate why a fixed mouse mapping may conflict with a tool. Align a model using each supported input. Verify final orientation and count unwanted corrections. Test that manipulating a handle leaves the camera unchanged. Cancel midway, then move without holding a pointer. The object should stay still.

## 6. Resumption and reading · progress, reading

[Task resumption research](https://doi.org/10.1145/2531602.2531710) found shorter interruptions with visual feedback and higher stress with punitive cues. Where a resume affordance already exists, indicate the last meaningful step. Verify that the displayed checkpoint is the one actually restored.

[A phone reading experiment](https://doi.org/10.1145/3706599.3720178) did not detect an advantage for pagination on the measured outcomes. Do not infer equivalence for all reading tasks. Keep the chosen format. Verify that returning from a note after a font change restores the same passage.
