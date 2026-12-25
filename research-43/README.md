# Round 43 · Wing, Liner and Kinetic

Open Review.html locally in Edge. Rate appearance first. Reveal the task and try both apps before voting on interaction. You can select a tie. Reveal when you are ready, and use Export CSV to keep a copy of your votes. Assignments and votes are scoped to the browser and file. Use synthetic sample data only.

Conflict.html is a separate blind ballot for Liner. It opens a captured browser state after two tabs replace the same words, one with Interval 314 and the other with Reprise 928. See whether you can read both without losing the primary text. Restart restores that pair's saved states. Each pair appears twice with different input order.

Results.html contains labels, task results and a screenshot divider. Keep pilot/ alongside it. An initial screenshot can move by many pixels when a line wraps. Similarity is a measure of how much the draft changed. Your design vote measures preference.

## Scope

These are controlled synthetic studies. Both revisions start from the same draft with the same design direction. The general revision is asked to improve behavior. The guided revision also receives the checks returned by the local 2.13.2 router. This measures the prompting harness, separate from IDE discovery. That router was frozen before inspecting the briefs. No later candidate is credited with these scores.

Each of three applications has one shared draft, two revising models and two repeats per model. One trial is one pair. Browser widths and individual actions are correlated. Results apply to these drafts. The gallery isolates each app in a local sandbox with in-memory storage. Reopen carries over that side's local storage only. The native browser tests separately exercise real storage in isolated contexts. The tabs use the same origin within an experiment.

See protocol.md for the primary checks and findings.md for the evidence and corrections. The separate same-phrase experiment is supplemental. Its storage captures contain synthetic fixture data. Controls that write immediately can save before the other tab's input. The overlap field identifies whether both inputs preceded the first observed write. Testing the same click order alone cannot guarantee simultaneous writes.

## Reproduce locally

Use Python with Playwright and Pillow plus a local Edge installation. Run review.py, conflict_review.py, report.py and summary.py using Python. Then run verify.py, reopen.py, report_check.py and check_conflict.py. These checks run offline and use the original model HTML. pack.py builds the archive and verifies an extraction. The stored prompt and output hashes are checked. The tests do not infer a model's hidden reasoning.

To repeat an individual task on a copy, pass its stem to the matching app script. For example, python wing.py wing-sol-draft. Recalculate report.py after a new run. The optional generator pilot.py is unnecessary for offline checks and can send model requests if invoked. Do not open untrusted generated HTML outside isolation.
