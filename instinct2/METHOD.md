# Recovery and bulk actions rerun

The comparison uses the same four business briefs, data service, two models and eight checks per app as the [previous study](../instinct/METHOD.md). It generates 48 new clients, with three repetitions per model, app and condition. Each baseline prompt hash matches the previous study. Both conditions were randomized together, and the scorer ran against opaque IDs without the condition manifest. The observer for Ctrl+S is the previously corrected version. The same test code ran twice per build. Replays are diagnostic. They do not add model samples. Use [the protocol](protocol.md) and [exact prompts](briefs.md) to see what each condition received.

## What changed

The shopping cart brief previously matched checkout alone. The new version prioritizes Undo and checkout for reversible removal and quantity changes. Undo guidance includes restoring the original count and position, keeping intervening edits and clearing stale recovery after checkout. Overlay dismissal should return focus. The chat rule now explicitly covers preserving a failed reply without overwriting newer text.

The orders brief previously missed bulk status updates. The selector now recognizes plural updates, batch and mass edits, domain qualifiers and changes to multiple selected records. The bulk rule asks for stable IDs and visible-page scope by default. It covers selection reset on filters, page changes and Back, snapshotting operations and preserving newer work. Navigation guidance retains non-sensitive query state. There is still a ceiling of four topics and 1,450 characters. Instructions for editor saving already passed all earlier publishing checks and were left intact.

The same hooks, portable skill and 51 topics remain available. No install into a live project, hosted publication or repository push was performed.

## Activation checks

- [36 local wording probes](routing.csv) tested Undo, bulk and distractors. The previous selector hit 1/10 Undo prompts and 1/10 bulk prompts and avoided both cards on 14/16 distractors. The frozen v2 hit 8/10 and 9/10 and avoided both on 15/16.
- [v2.1 results](routing-patched.csv) cover the same phrases after patching four gaps. The patch adds reversible deletion, remove actions and assigning owners to many tasks. It excludes a processing status monitor for overnight jobs. All 36 pass after development on those examples. These are regression checks, not independent accuracy estimates.
- [Release](UX-Instinct-v2.1.zip) includes the patch. [Frozen generation version](UX-Instinct-v2.zip) was used for the hosted run. The patch leaves the assembled bytes of all 48 benchmark prompts and all 51 catalog selections unchanged. Extra probes are local only. Hosted runs used deterministic prefix injection. Native client discovery remains unmeasured.

## Human review

[Your votes](prior-votes.csv) were matched to both archived IDs and conditions. The four choices are descriptive, all on the first GPT-6.2 Astra repetition. No reasons were supplied. No styling or workflow preference was inferred. The new side assignments use a different shuffle. The two review modes share the 24 revised outputs, so their results are not independent. The second mode pairs the new skill builds with all 24 unmodified old skill builds. No old score or vote is shown in the review.

The [offline version](Compare.html) isolates scripts in sandboxed frames with temporary storage. Some URL actions use a fragment fallback. For browser history and reload use the [loopback version](Local-review.zip). Extract the archive and run python start.py with Python 3.10 or later. The UI and 72 apps use separate ephemeral ports. Refreshing the UI clears votes and notes. Save them first. No real orders, accounts, messages or payments are involved. Use sample inputs only.

## Scoring and replay

All prototypes share synthetic business data. The test runner uses desktop Chrome. A missing element or workflow incompatible with the scorer can count as a miss. The rubric has dependencies. For example, restoring the exact number after removal also requires an accessible Undo button. Escape is a convention for overlays and may not fit a full-page cart. Ctrl+S must intercept native save and submit matching text. The IME probe uses a synthetic composing keydown. Neither overall visual quality nor accessibility certification is measured.

The extra tests in extra.py inspect only a few recognizable controls. The order probe picks an order, pages forward, picks another and attempts a status update. It reads the order IDs at the service boundary. An absent update is inconclusive. A cart probe attempts decrement from one unit, then activates Undo with Enter where available. These tests are outside the locked totals.

For a fresh browser pass from this directory use Python, Playwright with Chrome, and tiktoken. Run python corrected_checks.py with a new output folder for each pass. The evidence folders corrected and confirmed are the inputs to python analyze.py. Run python extra.py then python findings.py for secondary diagnostics, python deck.py and python package.py to assemble the review tools, and python inspect_deck.py, python inspect_deck.py live and python test_package.py to verify them. The archive contains local review files only. The release itself contains no generated apps. The sibling instinct directory supplies historical scores. Rerunning the hosted generator requires a separate scratch copy with an empty runs directory and authorized hosted Codex access.

### Bulk diagnostic clarification

The first exploratory script did not handle review dialogs. The second accepted confirmation and set a target status different from both orders. The final script submit.py also scopes the action to the bulk toolbar where present to avoid activating a similarly named status filter. It was applied to all 18 fulfillment builds, including the archived skill builds, using only the simulated service. findings.py uses verified for order IDs and extra for retail. None of these diagnostics alter the primary check scores. Cross-page selection may be intentional in some products. Here, selecting an order on page one followed by a different order on page two is expected to affect only the latter unless cross-page scope is explicit.
