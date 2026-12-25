# UX Instinct · Undo and bulk actions

[Blind review](Compare.html) · [Local review with browser history](Local-review.zip) · [Install the skill](release/INSTALL.md) · [Download v2.1](UX-Instinct-v2.1.zip)

Choose Revised skill vs no skill for 24 fresh pairs. Choose Revised vs previous skill for another 24 comparisons using the same revised builds against archived outputs. The second mode is a historical comparison. You may recognize repeated designs. Use Expand for a larger view, then record a preference and optional reason before revealing the labels. Export votes before refreshing.

## Your previous judgments

Your four votes were all GPT-6.2 Astra, run 1. You chose the skill for the support inbox and the unassisted build for publishing, fulfillment and retail. Automated checks favored the skill in all four. The new comparisons start with no votes. The old choices inform what to examine, but we do not know which design decisions drove them. [Verified votes](prior-votes.csv)

## Browser checks

| Slice | Prior control | Previous skill | Fresh control | Revised skill |
|---|---:|---:|---:|---:|
| Customer support | 37/48 | 47/48 | 35/48 | 48/48 |
| Publishing | 26/48 | 48/48 | 26/48 | 48/48 |
| Fulfillment | 13/48 | 40/48 | 13/48 | 39/48 |
| Retail | 19/48 | 35/48 | 18/48 | 48/48 |
| gpt-6.2-astra | 46/96 | 83/96 | 46/96 | 93/96 |
| gpt-6.1-sol | 49/96 | 87/96 | 46/96 | 90/96 |
| Round 1 | 33/64 | 57/64 | 32/64 | 58/64 |
| Round 2 | 31/64 | 56/64 | 30/64 | 63/64 |
| Round 3 | 31/64 | 57/64 | 30/64 | 62/64 |
| all | 95/192 | 170/192 | 92/192 | 183/192 |

Against fresh no-skill builds, revised builds scored higher in 24 pairs, tied in 0 and scored lower in 0.

Against archived previous-skill builds, revised builds scored higher in 10 pairs, tied in 13 and scored lower in 1.

## Individual checks

Each column counts passes out of six builds. The same two models contributed three fresh generations each.

| App | Behavior | Prior control | Previous skill | Fresh control | Revised skill |
|---|---|---:|---:|---:|---:|
| Customer support | Isolate conversations | 6 | 6 | 6 | 6 |
| Customer support | Restore draft | 6 | 6 | 5 | 6 |
| Customer support | Enter sends once | 0 | 6 | 0 | 6 |
| Customer support | Shift Enter adds newline | 6 | 6 | 6 | 6 |
| Customer support | Reject blank | 6 | 6 | 6 | 6 |
| Customer support | Composition safe | 6 | 6 | 6 | 6 |
| Customer support | Failed reply retained | 6 | 5 | 6 | 6 |
| Customer support | Newer draft survives send | 1 | 6 | 0 | 6 |
| Publishing | Isolate articles | 2 | 6 | 2 | 6 |
| Publishing | Protect unsaved revision | 6 | 6 | 6 | 6 |
| Publishing | Intercept Ctrl S | 2 | 6 | 3 | 6 |
| Publishing | Shortcut commits body | 2 | 6 | 3 | 6 |
| Publishing | Native undo works | 6 | 6 | 6 | 6 |
| Publishing | Failed save keeps text | 6 | 6 | 6 | 6 |
| Publishing | Type through pending save | 1 | 6 | 0 | 6 |
| Publishing | Save latest revision | 1 | 6 | 0 | 6 |
| Fulfillment | Filter matches | 6 | 6 | 6 | 5 |
| Fulfillment | URL stores query | 0 | 3 | 0 | 1 |
| Fulfillment | Reload restores query | 0 | 5 | 0 | 5 |
| Fulfillment | Escape clears query | 6 | 6 | 5 | 6 |
| Fulfillment | Search forgets hidden picks | 1 | 6 | 2 | 5 |
| Fulfillment | Page forgets hidden picks | 0 | 2 | 0 | 6 |
| Fulfillment | Details add history entry | 0 | 6 | 0 | 6 |
| Fulfillment | Back restores filtered list | 0 | 6 | 0 | 5 |
| Retail | Add reaches cart | 6 | 6 | 6 | 6 |
| Retail | Increase keeps focus | 1 | 6 | 0 | 6 |
| Retail | Cart survives reload | 0 | 6 | 0 | 6 |
| Retail | Quantity survives reload | 0 | 6 | 0 | 6 |
| Retail | Undo removal | 0 | 0 | 0 | 6 |
| Retail | Restore exact units | 0 | 0 | 0 | 6 |
| Retail | Lower quantity bounded | 6 | 6 | 6 | 6 |
| Retail | Escape restores cart opener | 6 | 5 | 6 | 6 |

## Additional diagnostics

These exploratory probes are separate from the main scores. One tries a status update after selecting a row, changing pages and picking a second row. The other tries keyboard recovery after decrementing the last unit. A missing update can mean an unsupported control flow. It is not proof of a defect.

| App | Condition | Observations |
|---|---|---|
| Retail | Previous skill | 1 removed without visible undo, 5 minimum protected |
| Retail | Fresh control | 4 removed without visible undo, 2 minimum protected |
| Retail | Revised skill | 6 keyboard undo worked |
| Fulfillment | Previous skill | 4 hidden ID submitted, 2 only current selection |
| Fulfillment | Fresh control | 6 hidden ID submitted |
| Fulfillment | Revised skill | 6 only current selection |

## Interpretation

This is a development rerun using four known briefs. The only difference in the new base requests is the deterministic skill prefix in the treatment. Historical changes mix model variation and skill changes. A higher check count does not demonstrate higher human preference. Browser tests exercise specific conventions in local business prototypes, with simulated storage and writes. No live transactions or customer data were involved.

On identical-code replay, 0 of 384 checks differed. The first pass supplies the scores. See [per-build evidence](builds.csv), [per-check totals](behaviors.csv), [per-run results](runs.csv), [replay differences](variations.csv), [exact prompts](briefs.md) and [method](METHOD.md).
