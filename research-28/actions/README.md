# UX Instinct 2.10 · Commands in context

[Download the candidate](UX-Instinct-v2.10.zip) · [Install](release/INSTALL.md) · [New guide](release/ux-instinct/references/commands.md) · [Trial protocol](protocol.md)

The selector now recognizes common command labels for 91 topics. The design still comes first. The interaction pass uses at most four topics and 1,450 characters. The ZIP includes the portable skill, optional project hook, examples, original source links and tests. This work does not change any active UX skill installation.

## New interaction checks

- **Scheduled messages** retain a destination, time and zone. If cancellation races delivery, show the actual outcome. Avoid suggesting a tab timer guarantees closed-app delivery.
- **Message search** preserves scope, exact destination and return context. Recheck access when opening a result.
- **Recovery snapshots** support comparison and cancellation without losing edits. Verify the result by reopening it from the expected record.
- **Linked scene trees** use stable IDs and preserve focus when revealing a selected object. Box zoom and box selection have different effects.

## Evidence and limits

I screened 261 guide paths and selected 24 headings for a routing challenge. A script added a standard build instruction and app context, and expanded compound command names. The heading text originated in public product manuals in the local archive. Expectations were assigned by the developer. Some of the same manuals were used earlier. The guide sample measures whether the intended topic or flag appeared. It does not prove that all selected advice was relevant or that an agent implemented the behavior.

The frozen 2.8.2, 2.9 and 2.9.1 builds each met 11 of the 24 expectations. Version 2.10 met all 24 after tuning. These are now regression cases. Thirteen original guide passages are linked from the new reference and verified from archived bytes during the build. One new ambiguity was “picking a color” in a 3D app. This should not select object picking.

All 34 extracted-package tests passed, along with 56 earlier probes, 40 indirect cases and 36 later cases. These sets include development examples. The portable skill validator accepted the package. The candidate has yet to demonstrate generalization against independent users' decisions.

[Topic results](results.json) · [Guide cases and baseline](../language/guide-results.json) · [Source records](locators.json) · [Previous blind comparisons](../Review.html) · [Earlier trial findings](../focus/REPORT.md)

## Reproduction

Run python research-28/actions/update.py --package from the workspace with the prior release and source archive. The public-facing ZIP does not require those resources. From a clean extraction run python -m unittest discover. The trial generation runner is separate and uses hosted model inference. Browser tests run offline with synthetic content.
