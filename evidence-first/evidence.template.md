# What to test and where the evidence stops

Use the relevant case after the first design pass. The studies below were reviewed at abstract level. The product manuals illustrate particular conventions. The tests are proposed applications of that evidence. They are not validated effect sizes or universal mandates.

## 1. Correction and review · validation, wizard, identity

A [controlled study with 65 participants](@10@) tested twenty form changes together. People completed the revised forms faster with fewer attempts. It cannot attribute the effect to one component. A [form navigation case study](@11@) highlights how separate steps hide related inputs. [Error summaries](@17@) and [review-page guidance](@15@) give concrete patterns.

Submit a form with a missing postcode and an invalid date. Follow each summary link with the keyboard. Open the right step before moving focus. Correct both without discarding valid input. On the review page change a choice that determines later questions. Ask only newly required questions and return to review. Check submitted values for obsolete hidden answers.

A [350-person survey across three contexts](@9@) found exclusion and discomfort with forced binary answers. If a product already asks about gender, test a skipped answer and an existing self-description through edit and save. Respect the service's purpose and data contract. Do not introduce another demographic question.

## 2. Shopping and consent · productdetail, consent

[Screen-reader shopping research](@0@) supports logical structure. [A study with 14 blind shoppers](@1@) found faster item exploration with a richer alternative interface. Neither study establishes a particular card layout. Follow existing headings to compare a property across variants. Verify price, availability and the selected option still refer to the same variant after a slow response.

[Cookie notice research](@2@) reports missing headings and failures of announcement. The [cookie banner pattern](@16@) includes acceptance and rejection. Test refusal by keyboard and inspect actual optional storage after reload. Keep access to the next control when the banner disappears. Do not turn every notice into a focus trap.

## 3. Group chat · readstate, chat, notifications

[A group-chat study](@3@) explored how summaries and annotations support catching up. For an existing digest, jump to the actual message, then return without losing the reading position. Avoid adding a summary feature solely for this check.

[Reading policy](@19@), [mark unread from here](@20@) and [receipt sharing](@21@) are separate decisions in Zulip. Test two rooms, one muted. A background fetch should not emit a receipt. Mark from a specific message in a filtered view and check that unrelated rooms are unaffected. Preserve the product's own unread semantics.

[A small preference study](@4@) suggests users can understand explicit delivery options. [Context research](@5@) cautions against equating conversation with unavailability. Check the mute scope and mentions exceptions using existing settings. Avoid inferring availability or collecting sensor data.

## 4. Undo and selection · historyscope, bulk

[Undo and erase episodes](@7@) helped uncover severe problems in a 35-person modeling study. In a synthetic session, replay the preceding gesture to distinguish a wrong mode from normal exploration. Avoid adding telemetry. [Regional undo](@8@) was studied on shared large surfaces. It motivates testing scope, not a universal viewport-based history rule.

For an editor with history, drag one object, change another independently, then undo. Inspect the affected IDs. In a [table with range selection](@14@), compare Shift+Space with Shift+click across a locked row. Reorder and repeat. No stale anchor should select hidden records. Apply this only when the component supports a range.

## 5. 3D controls · manipulation, media

[Input comparison in a docking task](@13@) found similar precision but different completion times. [Navigation styles](@18@) illustrate why a fixed mouse mapping may conflict with a tool. Align a model using each supported input. Verify final orientation and count unwanted corrections. Test that manipulating a handle leaves the camera unchanged. Cancel midway, then move without holding a pointer. The object should stay still.

## 6. Resumption and reading · progress, reading

[Task resumption research](@6@) found shorter interruptions with visual feedback and higher stress with punitive cues. Where a resume affordance already exists, indicate the last meaningful step. Verify that the displayed checkpoint is the one actually restored.

[A phone reading experiment](@12@) did not detect an advantage for pagination on the measured outcomes. Do not infer equivalence for all reading tasks. Keep the chosen format. Verify that returning from a note after a font change restores the same passage.
