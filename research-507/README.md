# Visual review · Round 507

[Open the 12 blind pairs](http://127.0.0.1:48731/507/Review). Choose Desktop, Split or Phone. Select either image and switch sides with Left and Right. Submit a design vote before trying the live apps. Use Next design to work through unrated pairs. Try live apps preserves the A/B order. Full screen uses the live app and New tab starts independently.

## What is being compared

The existing generations are paired by model, brief and run, with fresh randomized sides and separate local ballots. Each brief has two Astra 6.3 and two Sol 6.2 pairs. Leafpress uses study 491 with the automatic 2.18.28 condition from study 488, Halftone uses 497 with 2.18.30, and Towpath uses 504 with 2.18.31. Each is compared with its original plain generation. The new 2.18.32 preview did not produce these apps. Do not pool these rounds as evidence for one release. Earlier exposure can influence recognition. Submit before trying the live app to preserve the design-first ordering. The hub records reveal status but cannot prove the reviewer has never seen an app.

## Checks

build.py verifies the original published file hashes and reuses the recorded images and live apps. verify.py checked all 72 image identities in both phone and desktop sessions, correct mapping to all live iframes, arrow navigation, desktop fullscreen, isolated tabs on the first three pairs and in-memory state across switching views. ballot.py exercised design-only submission, reload, updates, reveal flags, failure recovery and fresh ballots against disposable storage. No test submission used the live inbox.

geometry.py ran against the frozen builds for 488, 497 and 504. report.py verified the evidence and wrote geometry.csv. All 72 opening views and 48 four-line draft states loaded without page-level horizontal overflow. All drafts matched their test input. Four assisted Halftone opening states had a floating control intersecting text. One plain Halftone draft at 390 px had the same issue after typing, covering attachment metadata. The six flags in plain Leafpress are on transformed 3D cover text. A phone spot check showed projected artwork, so those flags remain inconclusive. Towpath had no detected label intersections. Rectangle tests miss some visual problems and cannot rank designs.

## Archive scope

index.py scanned four local acquisition categories for seven selected project repositories. coverage.csv lists 2,270 records. After excluding 310 records shorter than 350 characters and three exact duplicates, 1,957 remained as candidates. The length threshold is a triage choice. Translations and near-duplicates may remain. [Fourteen reviewed references](sources.md) link to exact revisions. citations.json records compressed source locations and checksums verified by report.py. This is a targeted sample of the scraped archive. No source dump was included in the preview.

[The next study](../research-509/protocol.md) holds the prior condition fixed and compares the new reminder against both the earlier hook and plain output.
