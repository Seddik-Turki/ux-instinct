# Folio · Diagnostic replay

Open [Review.html](Review.html) for the unedited generated apps and [Conflict.html](Conflict.html) for competing saves in both typing orders. The general versions are the same apps used in Round 51. You may recognize their appearance or behavior. Each gallery uses separate, local ballot storage. Export the votes with their original names.

After voting see [Results.html](Results.html), [findings.md](findings.md) and [versions.csv](versions.csv). The original skill results and control measurements in prior come from Round 51. Every control and draft HTML hash must match. The controlled manual edit in Round 52 is excluded.

Read [protocol.md](protocol.md) before interpreting the comparison. This small targeted test uses one shared design and two revisions per model. Do not infer general reliability or design preference from the observed counts.

Run compare.py to rebuild the measurement and recovery pages. Run review.py for the initial gallery. The verification scripts use Edge and Playwright in disposable browser contexts. The report uses Pillow. The inference harness is independent of these local checks.

The local [ballot reader](Ballots.html) accepts both CSV exports. To repeat the full archive checks use pack.py with Node, Python, Pillow, Playwright and Edge available. The recovery gallery requires a captured save on both sides. A startup failure remains in the main gallery.
