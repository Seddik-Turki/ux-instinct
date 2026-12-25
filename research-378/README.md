# Sending from a second tab

[Try Link tab](http://127.0.0.1:48731/376/Review) · [Results](summary.csv)

handoff.py uses two ordinary tabs in one offline browser context. Type a note and draft in the first. Open the second. In one scenario, leave the first tab alone. In the other, replace its draft with a new one. Send the original from the second tab. Inspect the first tab after Undo and Redo, close both and reopen. A pass requires one shared post, no resurrection of sent text, retained notes and the expected draft after reopening.

report.py verifies source and image hashes for both scenarios and the three separate reload tests in study 376. linked_live.py compared the unchanged-draft interaction in the gallery against native results in all six running study 376 apps and the three running assisted study 370 apps. The original study 374 repair supported unchanged drafts in both tabs but silently declined to post when the other tab had already superseded the draft. A refusal could be reasonable if explained. This test scores completion, so a visible conflict resolution would need separate review.

The study 379 diagnostic kept later edits in both scenarios. diagnostic.py and lineage.py run repairs separately. No diagnostic scores enter summary.csv.
