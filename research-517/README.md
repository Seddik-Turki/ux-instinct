# First impressions

[Review eight pairs](http://127.0.0.1:48731/517/Review). Select Desktop, Phone or Landscape and open either image to inspect it. The left and right arrows switch sides. Rate design with A, B or Tie. Next design lets you rate every opening view first. Try live apps locks the current design choice on this ballot and enables the separate interaction vote. Submit at any point to save rated pairs locally. Update votes submits further choices. Reveal requires an interaction choice. CSV backup masks identities for unrevealed pairs.

This is a new ballot using previously generated applications. Folio uses 475 plain vs automatic 2.18.24 and Switchboard uses 495 plain vs automatic 2.18.29. Each has two repetitions per model of Sol 6.2 and Astra 6.3. A repeated viewer may recognize the designs. Different revisions and applications should be reported separately. These samples do not measure 2.18.33. The lock prevents accidental revisions after live exposure in this page. It cannot guarantee blinding across browsers, independent ballots or earlier visits.

## Evidence

- source.py verifies both published source digests. capture.py recorded the unmodified embedded app sources in offline sandboxed frames at 1280 × 860, 390 × 844 and 680 × 360. The first capture method closed before saving a frame. The completed pass used a local intercepted browser request. All 48 views returned content without script errors or page-wide horizontal overflow.
- review.py builds the gallery. verify.py checked 48 image hashes per viewport, side mapping, keyboard inspection, landscape sizing, fullscreen and independent tabs for every pair in Edge. checked.json records the passing sessions.
- ballot.py uses an isolated database. It tested partial submission, changed votes before opening live mode, reload persistence of the lock, reveal flags, redacted CSV, network failure and retry, and a new ballot. No QA votes went to the live inbox.
- The hub loads compat.js through submit.js on the five earlier visual rounds. Reopen requested protocol 67 from apps that spoke 63. The compatibility handler accepts a snapshot only from the pending connected source frame. The original gallery files and ballot digests are unchanged. After a timeout on 514, reopen.py verified a fresh document retained a practice storage marker in one sample on each of 507, 510, 511, 512, 514 and 517. The new shell uses 63 directly.

## Source review

archive.py scanned 1,260 first-party editor and commerce records. 1,199 remained after a short-text and exact duplicate filter. Of 63 matching records, repeated language and versions can describe the same convention. archive.json stores exact URLs, file locations, line numbers and text hashes.

- [PrestaShop admin actions](https://github.com/PrestaShop/user-documentation-v8-en/blob/ee3d8a91ea7e9e0a23e3738aa4a6d749f7731dcb/user-guide/discovering-administration-area.md) distinguishes saving in place from saving and leaving. [Adobe product workspace](https://github.com/AdobeDocs/commerce-admin.en/blob/815ccfa06410a4fe611bb6f0d1681e95797f6289/help/catalog/product-workspace.md) offers several destinations after a save. In this review, submitting leaves the current pair open. Navigation is a separate action.
- [Adobe quotes](https://github.com/AdobeDocs/commerce-admin.en/blob/815ccfa06410a4fe611bb6f0d1681e95797f6289/help/b2b/quote-price-negotiation.md) separates a draft from a later commitment. A local choice and a confirmed submission need distinct feedback.
- [ONLYOFFICE version history](https://github.com/ONLYOFFICE/web-apps/blob/f79972a400c3a696490094961772d1f86fac1b82/apps/spreadsheeteditor/main/resources/help/en/HelpfulHints/VersionHistory.htm) illustrates reviewing changes over time. The hub keeps the latest submitted state per ballot. Use a separate ballot for a distinct assessment. The first-impression lock is a study design decision.
