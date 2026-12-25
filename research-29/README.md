# UX Instinct · Round 29

Extract the full folder, open [Review.html](Review.html), and judge the design before opening the task. Try both sides, then vote on interaction separately. Use fictional data only. Ballots and A/B assignments are local to this browser when local storage is available. Export before closing. The CSV includes the key. Read [Results.html](Results.html) after voting. Use its image divider to compare the draft and either revision. The image panel uses the pilot folder, so keep the extracted files together.

## What survived the blind test

Five of six planned pairs are available. Relay and Folio have both revisers. Axis has the Sol pair. The Astra control returned an error twice. The retry also raised an error alongside a message event, so the frozen runner saved no usable control. Both failed calls are excluded from usage totals. The unpaired Astra skill output is excluded from pairwise comparisons. The archive includes the standalone fullscreen observations, clearly identified by model and arm. The scorecard reports each tested behavior separately.

- Both assisted Folio revisions preserved both articles through forced overlapping writes. Neither control did. Both assisted revisions offered working Undo and Redo review buttons. Ctrl+Z did not reverse the review action in any of the four revisions.
- All four Relay revisions passed the planned offline checks. All four lost a queued message in the supplemental two-tab test. The selector supplied general chat and action feedback but missed the outbox topic. General advice alone did not prevent stale writes.
- Both Sol Axis revisions passed the observed part selection, focus, drag, cancellation, resize and visibility checks. Neither toggled fullscreen with F. Only the unpaired Astra skill revision did. Fullscreen was an additional diagnostic, outside the brief.
- The assisted revision changed fewer resting pixels in all ten matched comparisons. These are five pairs seen at two widths. Human preference remains unmeasured.
- In matched trials the assisted revision added 233–260 input tokens per call. Observed inputs include hosted runner overhead. There is no cost estimate.

## What was tested

The [three briefs](briefs.json) specify products and fixtures. Relay is a regatta messenger. Folio is a magazine copy desk. Axis is a geometric camera assembly. None of the briefs names an interaction check. The plan calls for two revisions of each original HTML draft per model. The control received general behavioral feedback. The other revision received the same prompt plus automatically selected checks. Both models saw exactly the same original for each app. The two models are gpt-6.1-sol and gpt-6.2-astra. Design direction was the same for all arms. This is one sample per condition, not a reliable model ranking. Earlier replay cases are separate.

The [frozen protocol](protocol.md) and [supplemental checks](supplement.md) distinguish planned actions from new diagnostics. The final gallery randomizes assignments. Browser tests are developer-scored and were not blind. The runner used a scripted call to the selector, so measuring client discovery requires a separate test. The assisted revisions used the frozen local UX Instinct 2.10.6 package. Control prompts did not contain its checks. No live accounts or production data were tested. The candidate is included for inspection and has not been installed.

## How to read the evidence

- [Interaction matrix](matrix.csv) reports each control and skill outcome at 390 and 1280 CSS pixels. Redo requires successful undo. A failed prerequisite prevents an end-to-end pass. Missing explicit review controls are marked absent. When a selector or test could not establish the result, the report shows unclear. Each width is another view of the same app.
- The gallery simulates temporary storage and locks in isolated frames. Standalone checks use local browser storage, simulated connectivity and intercepted test pages. An overlapping save is forced during another write. Idle observations cover a short interval. A tab test does not establish behavior across machines. The extra keyboard test uses desktop Edge on an isolated origin.
- [Screen differences](drift.json) count pixels with any RGB channel changing by more than 16 from the common draft. The threshold filters small rendering differences. It cannot measure taste. Mobile object bounds approximate opaque non-background geometry and exclude the horizontal guide line.
- [Token counts](cost.json) are usage records from the generation calls, including their surrounding context. Cached input is part of the input total. They are not billing amounts. The checks were added only to the assisted revisions, after a draft existed.
- [Research notes](conventions.md) cover draft recovery, existing shortcut preferences and selection scope. They were recorded after freezing the skill and were not provided to the models.

