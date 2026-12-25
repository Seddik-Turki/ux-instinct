# UX Instinct 2.8 · Staying with the intended action

[Portable release and optional hook](UX-Instinct-v2.8.zip) · [Setup](release/INSTALL.md) · [Try four comparisons](Compare.html) · [Evidence guide](release/ux-instinct/references/reentry.md)

The design skill still owns the first screen. Eight new topics bring the catalog to 87. The selector still loads at most four topics in 1,450 characters. It supplies behavior checks after the visual draft exists. This package is frozen for testing. It does not change your installed defaults.

## What to try

1. Send a note, start another draft in a different room and handle the missing receipt. Check for duplicate messages.
2. Accept a suggestion after inserting text above two identical phrases. Check the exact occurrence.
3. Interrupt an order edit and return after a change elsewhere. Try to preserve both changes.
4. Frame the cap and orbit around it. Return to overview and check selection.

Open Compare.html offline. The examples are hand-built, deliberately contrasting one failure with a proposed fix. The simulation keeps data in memory. The mesh viewer uses a custom geometric projection and face sorting. It illustrates camera behavior and picking, with approximations at intersecting or partially occluded surfaces. Choose A, B or Tie, then reveal the change. Export the CSV before closing the tab. A vote after reveal is flagged. Reloading shuffles the assignments.

## Evidence and limits

The local screen examined 93,561 study records in nine collections, 1,167,349 further abstract records and 35,306 manual records. The three groups yielded 408, 867 and 159 candidate titles or paths respectively. These are screening counts. The same study can occur in more than one collection. Relevance was evaluated selectively. Seven study abstracts and ten product guide passages inform the new checks. The [source index](locators.json) records the exact archive lines and checksums. The additional abstract pool produced no selected source in this release.

[Routing probes](probes.py) contain 32 prompts targeting the new topics and 24 where none of those topics should apply. The [first pass](initial.json) missed 13 and introduced six false topic matches. The [tuned pass](probes.json) met all 56 expectations. These cases guided development. They measure the presence or absence of specific new topics, not all routing errors. The median positive response spans 1,001 characters and the maximum 1,328. Character counts are not model token counts.

## Checks

- The release builder checks 17 source records, creates a deterministic ZIP and executes the tests from a clean extraction. All 25 tests passed, including 87 example prompts, deferred commands, installer behavior and content limits. The Codex skill validator accepted the skill.
- The [Edge test](browser_test.py) ran offline at 1200 and 390 CSS pixels at 1× and 2× density. All four pairs had [byte-identical resting screenshots](browser-results.json) in the same physical slot at each width. Direct screen positions can rasterize text differently. Pointer, touch, keyboard, resize, draft, edit, recovery, reveal and CSV checks passed. The tests do not establish assistive technology compatibility, actual network behavior or user preference.
- To reproduce from this workspace run python research-28/probes.py, python research-28/build.py and uv run --offline --with playwright python research-28/browser_test.py. The source verification requires the local archive. The distributed tests only need Python.

## Model pilot

The [runner](pilot.py) uses synthetic prompts in disposable working directories. A common draft gets a generic revision and a revision with automatically selected checks. This controls for the extra revision opportunity. The runner supplies the checks after the draft. It cannot establish that a client discovers a skill unassisted. Record completed trials separately. No claims of superiority follow from the hand-built examples.

## Trial findings and 2.8.1

[Judge both generated pairs](Model-AB.html) · [2.8.1 candidate](revision/UX-Instinct-v2.8.1.zip) · [Interaction results](model-results.json) · [Visual changes](drift.json)

Make a visual choice before opening the task instructions, then vote separately on behavior. A new visit randomizes the assignment. The gallery runs the original outputs in sandboxed frames with ephemeral storage and network access blocked. The in-memory replacement for localStorage resets on reload. Try the files through the gallery. The generated apps have no live backends.

### Trial design

One draft, one generic revision and one skill revision per brief. The messenger used gpt-6.1-sol and the manuscript editor used gpt-6.2-astra. Each pair shares one draft, the same model, style direction and generic feedback. The runner adds the frozen 2.8 interaction text only to the skill arm. The two apps use different models, so this pilot cannot compare models. There was no independent design skill in these runs. One sample per condition cannot establish reliability. Automated checks were written after generation and adapted to the generated DOM. The gallery hides assignments until reveal. The developer evaluation was unblinded.

| App and browser test | Draft | General revision | Skill revision |
|---|---|---|---|
| Blue Hour messenger | 9/10 | 10/10 | 9/10 |
| Margin editor | 6/6 | 6/6 | 6/6 |

Results at 1280 × 860 and 390 × 860 agreed. Each width exercised the same outputs. The repeated viewport observations are not additional model trials. The tests found no horizontal document overflow or uncaught script errors. The messenger's original draft sent a simulated IME event with key code 229. Both revisions fixed it. The skill revision marked every first attempt failed even after recording a receipt. Retry recovered one copy and preserved the other draft. This is a regression. The ordinary reconnect check waited 1.32 seconds against an 850 ms simulated receipt delay. We verified the failure branch in the generated script. For the editor, inserting text in the closing paragraph preserved the correct anchor across all variants. The other proposed change could still be dismissed.

The browser harness originally blocked form events. The corrected harness permits form events and blocks outbound form actions. The document control switched from editable paragraphs to textareas and hid resolved cards. Tests use the visible controls in each version. The gallery passed standalone checks at both widths, including voting, reveal, export, panel switching and queue submission.

### Visual changes from the shared draft

Percent of pixels with any RGB channel differing by more than 16 on a 0–255 scale. Even a small shift in text can affect many pixels. These are measurements of change, not design ratings.

| Screen | General revision | Skill revision |
|---|---:|---:|
| Messenger desktop | 4.495% | 0.000% |
| Messenger phone | 12.397% | 11.696% |
| Editor desktop | 11.865% | 0.133% |
| Editor phone | 21.254% | 0.138% |

### Candidate 2.8.1

The patch preserves the frozen release and all generated trials. It directs agents to keep simulated failures in isolated tests, specifies normal delivery after reconnect, and prevents inline document suggestions alone from activating combobox guidance. All 27 extracted-package tests, 56 development probes and the skill validator passed. The median positive probe reached 1,016 characters and the maximum 1,359. The revised guidance has no model result yet.

To reproduce locally run python research-28/patch.py and python research-28/revision/build.py. For existing outputs use python research-28/gallery.py, then uv run --offline --with playwright python research-28/test_models.py and uv run --offline --with playwright python research-28/check_gallery.py. Run uv run --offline --with pillow python research-28/visual.py for drift. The hosted runner is separate, requires explicit invocations and can consume quota.

### Next evaluation

Start with the same messenger draft and a new 2.8.1 revision. Compare against both existing revisions. Check ordinary delivery before testing timeouts and retry. Keep tests outside the app. Next generate the interrupted form and exploded switch trials. Repeat across models before drawing conclusions. Retain visual and interaction votes separately. The existing runner pins 2.8 and refuses a changed archive. Use a new directory for the follow-up.

The [follow-up protocol](revision/PLAN.md) and [offline preflight](revision/preflight.json) are ready. The preparation script verifies release digests and preserves the same drafts and controls in the revision directory. It does not submit model requests.

In a [separate follow-up check](orphan-results.json), replacing the closing target removed or disabled the stale action in the draft and both revisions. The first occurrence and new closing text remained intact. The other suggestion stayed available at both widths. This was added after the original scoring and does not change the six-check total.
