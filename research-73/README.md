# Margin · study 73

Open Review.html offline first. Vote on appearance before expanding the interaction task. Try both sides in solo view, export the ballot and repeat in Revision.html. The second comparison shares an app with the first, so recognition can affect the second vote. For a blind first impression, choose one comparison and defer revealing until both votes are recorded.

## Test the recovery path

Insert a few words at the beginning, accept the suggestion and wait a second. Reopen the same side. Press Ctrl+Z in the editor and check whether the suggestion returns with your own words intact. Ctrl+Shift+Z should reapply it. Also try rejecting a suggestion before leaving. The separate version test saves a snapshot, changes the article again and checks that viewing the saved version leaves the latest draft alone.

## Results and limitations

Review pairs a plain response with 2.16.2. Revision pairs 2.16.1 with that same 2.16.2 response. The earlier two are archived from study 71. All three use the same starter, prompt and gpt-6.2-astra model. This is a repeat on a known task with one sample per condition. The two viewport sizes test the same code. No human preference has been inferred.

All three retained the saved version. Plain restored the accepted edit but failed the combined undo and redo checks. The earlier guided app handled those checks in session but lost the latest draft after reopening. The new response passed both sequences at 390 and 1280 CSS pixels. Reopening after a decision was tested for Accept only. Browser tests closed the tab after 900 ms and opened a fresh tab in the same context. This does not test abrupt crashes or device sync.

The adapter supplied context.txt automatically. The model attempted the local checks command and it failed. The fallback was present in context. This run cannot establish which instruction caused the behavior or verify native Codex hook delivery.

checks.csv contains per-width results and SHA-256 fingerprints. Reopen undo requires restoration and redo requires successful undo. The offline galleries use simulated per-side storage. Edge checks compared their returned editor states with the standalone tests and verified voting, reload, reveal and CSV export.
