# Does Save preserve a different version?

[Interactive repair pairs](http://127.0.0.1:48731/300/Review) · [Original study](../research-297/README.md)

The Blue Gate begins with Birch 416 visible. Select the older Hazel 527 draft. In an editor showing numbers, hover to read the titles or select them to inspect the text. Save without typing and use the review page’s Reopen button. Both sides use the same generated interface and the same initial draft data. The position of the manual repair is randomized. Message trials check for regressions.

In the first Astra build both drafts had a saved flag. The editor defaulted to the newest edit. The isolated repair records a choice ID on Save and uses it on a fresh open only if the revision is still available. In the second Sol build, unchanged text caused an early return. Its repair allows explicit Save with multiple versions to create a revision even when the text is unchanged. This can create extra revisions, so the candidate skill favors storing a choice ID.

Both original editors reopened Birch. Both repairs reopened the complete Hazel text. Both originals and repairs sent the selected message exactly once. These are within-app diagnostics on two known failures. They do not establish that a skill can generate the repairs.

Run proof.py and sol.py with Playwright, Pillow and Edge. Then compare.py, verify.py 390, verify.py 1280 and ballot_test.py. All 16 side, task and width checks matched the native experiments, with a separate temporary vote inbox.
