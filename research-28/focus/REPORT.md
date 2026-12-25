# UX Instinct · automatic selection and the second action

[Review the generated pairs](../Review.html) · [Try two tabs](Two-tabs.html) · [Get the 2.9 candidate](../context/UX-Instinct-v2.9.zip) · [Original behavioral demonstrations](../Compare.html)

Make a visual choice before opening the task. Then compare the interaction and vote separately. Download your choices before closing the page. The simulations use fictional content. A/B assignments change on reload. The combined page identifies the skill revision and model on reveal. The two-tab exercise runs the generated Plotline variants in sandboxed frames, preopens the first application, and relays saves between each side’s two frames. Wait for the saved list to update before the second save. This is an asynchronous simulation. The separate automated storage test uses two browser pages on one isolated origin with real localStorage.

## What changed

The skill routes at most four of 87 interaction topics after the design pass. The checks stay within 1,450 characters. The 2.8.1 revision separated ordinary delivery from simulated failures. The 2.8.2 revision connected history to review decisions and required a usable path out of a save conflict. The 2.9 candidate changes when those rules are selected. The generated comparison uses 2.8.1 and 2.8.2. None of those outputs should be attributed to 2.9.

### Messaging

Blue Hour started from a generated cinema messenger. The first 2.8 skill revision recorded delivery and then forced a failure for every first attempt. A fresh 2.8.1 revision drained the queue by 1.32 seconds and kept the other room's draft. The prior failure was still present at five seconds. The generic revision and 2.8.1 revision both passed ten checks at two widths. Both preserved two intentional identical messages through rapid connection changes. Their phone layouts gave the message log more space and moved the outbox below the initial viewport. The draft had overlapped the storage notice.

[Delivery timing](../revision/delivery.json) · [Additional room checks](../revision/stress-chat.json)

### Document editing

Margin used an article with the same phrase near the beginning and end. Adding another identical phrase inside the closing paragraph made this a harder targeting test. The basic accept and dismiss flows worked without the skill. A keyboard undo in the 2.8.1 revision restored wording but left the suggestion closed. The 2.8.2 Astra revision supplied per-suggestion Undo and Redo controls. They restored the words and proposal state together. Its Ctrl+Z did not reverse that action. Sol's 2.8.2 revision instead restored the wording and suggestion with Ctrl+Z. The generic revisions did neither in the same test. The ordinary text check and proposal check are separate. A redo that looks right after an inert undo is not counted as success.

[Button tests](review-buttons.json) · [Keyboard tests](edit-history.json) · [Other model](../cross/edit-history.json)

### Interruption recovery

Plotline tested a three-step application. Basic recovery through the list worked in the initial draft. Recreating the page with a copy of the saved data verified rehydration. This does not prove recovery from a machine crash. The skill-assisted 2.8.1 version returned focus to the unfinished field, while the Sol 2.8.2 revision returned to the step without focusing that field. Astra 2.8.2 did restore field focus.

For the two-tab test, the second page saved first. The original page then saved a stale edit. Both generic revisions lost the second page’s change, even when editing different applications. Both 2.8.2 skill revisions preserved the different entries. These tests use sequential writes from stale pages. They do not establish atomicity under simultaneous writes.

On the same entry, the 2.8.1 version blocked the stale write but offered no working copy button. Its transient warning interfered with Save for about 4.4 seconds. In the Sol 2.8.2 revision the warning left Save reachable. A new copy action preserved both versions under distinct IDs. The copy reopened after loading the list again. In the Astra 2.8.2 revision the conflict automatically created a third entry with a distinct ID. Verify its discoverability separately. The storage tests distinguish a working journal from a committed entry.

[Earlier results](../revision/collision.json) · [Copy and reopen](copy-check.json) · [Other model](../cross/copy-check.json) · [Blocked storage and focus](form-results.json)

### 3D interaction

Alloy uses original generated geometry for an exploded keyboard switch. In the Astra runs, touch selection, camera framing, mesh picking after a resize and stable selection during dragging worked in all three variants. The skill version kept the stem selected on return to overview. The generic revision and original cleared it. This is a convention to judge against product intent.

A synthetic cancellation without capture release produced an apparent failure. The browser-generated touch sequence produced a trusted pointercancel and lostpointercapture. Motion stopped and the next drag worked in all three. The centroid measurement uses the visible amber region, which changes with perspective. It is a check for large framing shifts, not an exact camera pivot measurement.

[Camera measurements](../revision/parts-results.json) · [Touch event traces](../revision/touch.json)

## Scope of evidence

Each trial uses a shared HTML draft, a generic revision and an independent revision with the selector output. Both revisions within a pair use the same reviser model and visual direction. In the cross-model pass, the second model revises the original shared draft. The draft filenames in that folder identify the reviser. [Mapping](../cross/mapping.json) records their actual origin. The automated runner extracts and supplies the local checks. This tests routing and revision effects. It does not test whether Codex independently discovers a skill, follows a hook or chooses to run the second pass.

The test scripts were adapted to the generated DOM. The experiments are development evidence. Variants are samples, screen widths are repeated observations of the same output, and visual differences are not user votes. There are no population-level or statistical claims. No genuine customer records, messages or production accounts were involved.

## Selector challenge

[40 development cases](../context/results.json) · [36 new cases](../context/unseen-results.json)

The challenge intentionally stressed indirect English descriptions. It is not a representative sample of all requests. Success means every named topic was selected. Exclusions require specified topics to stay absent, or silence where specified. The 2.8.2 selector hit 1 of 24 positives and avoided 15 of 16 unwanted activations. After tuning, 2.9 passed all 40 development expectations. On a separately written set, 2.8.2 hit 4 of 24 positives and 10 of 12 exclusions. Version 2.9 hit 14 of 24 and 11 of 12. These prompts were written by the same developer after freezing the versions, without an independent evaluator.

The 2.9 archive passed 30 clean extraction tests, the previous 56 routing probes, and portable skill validation. It remains a candidate. It can still miss free-form language. Current examples include an application that can be saved today and finished tomorrow, and a note on a selected sentence. The event-bus example incorrectly triggered messenger behavior.

## Matched comparisons

[Visual changes by trial](../Changes.html) · [Raw percentages](drift-summary.json) · [Reversed-model messenger and editor](../cross/model-results.json) · [Other 3D model](../cross/parts-results.json) · [Browser cancellation](../cross/touch.json) · [Fullscreen](fullscreen.json) · [Framing margins](clip-results.json)

In all ten desktop pairs and nine phone pairs, the skill revision changed fewer pixels than the generic revision. At 1280 × 860, median changed area was 0.559% with the skill and 5.646% without. At 390 × 860 the corresponding measurements were 1.509% and 10.995%, rounded. The Astra phone messenger moved more with the skill. The scans count a pixel when any RGB channel changes by more than 16 on a 0–255 scale. These are ten pairs based on four shared drafts. They are neither ten independent applications nor ten user votes. The phone messenger's extra movement highlights why a visual preservation metric is incomplete.

Both models passed the ten messenger checks and six document checks with and without guidance. Each retained both intentional sends after a rapid connection change. In the assembly, both skill revisions kept the stem selected on overview, while both generic revisions cleared it. No measured amber mask reached the border through three sampled rotations. Both skill revisions and both generic revisions passed a browser-dispatched touch cancellation sequence. Only the Astra skill revision supplied the focused F shortcut. It entered and exited fullscreen with controls present. The brief did not require fullscreen.

For the second form revision, the other model automatically created a separate record. The storage and fresh-list tests verified three distinct IDs and three list entries. The text warning check did not detect a conflict warning. The copy did not receive an explicit disambiguating title. The Sol revision offered an identifiable, reopenable copy. Both models' generic revisions lost the other tab’s saved change.

## Review guide

Begin with Review.html. Score each first impression before opening the task. Switch versions or expand either side. Reveal only after recording the two votes. The CSV distinguishes votes entered after reveal. Trial IDs identify the batch, app and reviser. Use Two-tabs.html separately for a simulated shared-store conflict. Changes.html links to the matching generated pair. Offline storage in the review is temporary.

## Checks performed locally

The combined review was tested in Edge at 390 and 1280 CSS pixels. The browser opened each pair and tested display switching, visual and behavior votes, reveal and CSV output. The two-tab test saved two notes in sequence, reopened both sides, verified the expected difference in committed entries and exported a vote. Separate browser tests exercised the real draft, control and skill variants at their recorded widths. Test adaptations included role selectors instead of assuming a particular form input ID. The 2.9 skill was tested after extraction. The research documents are in the skill ZIP under ux-instinct/references.
