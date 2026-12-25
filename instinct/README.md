# First drafts with feature-only briefs

[Try the blind comparisons](Compare.html) · [Full browser version](Local-review.zip) · [Read every prompt](briefs.md) · [Methods and limitations](METHOD.md)

Start with the two support inboxes. Type two lines with Shift+Enter, send with Enter, and switch customers during a slow reply. Vote before revealing the versions. The two apps can look similar while handling the same action differently. For browser history, use the local version. The exercises in the review page were never part of the generation requests.

## Findings

The baseline received no skill. The treatment received the frozen UX Instinct router output. No other design reference was supplied. We used synthetic local records and tested 48 unique, complete client implementations across two hosted models and three generations. The release activated for every brief. The additions were 67–128 estimated tokens.

| App | No skill | With skill | What changed |
|---|---:|---:|---|
| Coffee support | 37/48 | 47/48 | Enter sent once in all six assisted builds and none of the baselines. Both preserved per-thread drafts. |
| Travel publishing | 26/48 | 48/48 | Six assisted builds and two baselines saved with Ctrl+S. One baseline preserved edits made while saving, compared with all six assisted builds. |
| Order fulfillment | 13/48 | 40/48 | All six assisted builds supported Back from order details with the query restored. No baseline did. |
| Outdoor retail | 19/48 | 35/48 | All six assisted carts retained quantity across reload. Neither side provided tested Undo recovery. |
| **Total** | **95/192** | **170/192** | **49.5% to 88.5%** |

| Slice | No skill | With skill |
|---|---:|---:|
| GPT-6.2 Astra | 46/96 | 83/96 |
| GPT-6.1 Sol | 49/96 | 87/96 |
| Generation 1 | 33/64 | 57/64 |
| Generation 2 | 31/64 | 56/64 |
| Generation 3 | 31/64 | 57/64 |

Assisted builds scored higher in all 24 matched pairs. Eleven assisted builds and zero baselines passed all eight checks. Replaying the same code in fresh contexts yielded the same 384 outcomes. Results are sensitive to which conventions are rewarded. This rubric targets behaviors the skill teaches. It does not measure overall product quality, user satisfaction or whether the feature sets were equally complete. Use the manual comparisons to judge those tradeoffs.

Two measures went backwards by one build each. Five of six assisted builds retained a failed reply and five of six returned focus on Escape from the cart, versus six of six baselines for each. Only two assisted fulfillment apps cleared selections after leaving and returning to a page. The store triggered checkout guidance alone. The order brief used the phrase “bulk status updates,” which missed the bulk card. The frozen selector has room to improve on indirect wording.

## Audit trail

The original corrected-for-navigation [pre-audit scores](locked-scores/behaviors.csv) were 91 and 158. After joining assignments we noticed the capture-phase Ctrl+S observer sampled defaultPrevented before later listeners ran. The revised observer retains the event and reads it after dispatch. All 12 unchanged editors ran twice more. Only the two shortcut checks changed. Other app scores carry forward. See [per-behavior totals](behaviors.csv), [each generation](runs.csv), [all build hashes and checks](builds.csv) and [the correction script](recheck.py). The application code and frozen package were never revised during this comparison.
