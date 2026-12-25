# UX Instinct 2.17.73 candidate

[Package](UX-Instinct-v2.17.73-candidate.zip) · [Canopy routing](../research-309/README.md) · [Two-message example](../research-311/README.md)

Includes the unit-aware 3D inventory trigger. When both drafts are selectable in the compact editing flow, the new reminder tells agents to avoid filling the composer with an alternative after Send. The reference adds a two-message test and explicit retrieval of the remaining draft.

An early insertion displaced chart and language guidance, causing four failures recorded in initial-failures.log. The reminder now runs after composition of the other guidance, only if it fits. Kiln grows from 1,410 to 1,447 characters. Canopy stays at 1,446. All 81 historical prompts remain within the 1,450-character cap.

Run build.py, units.py, python -m unittest discover -s release, probe.py, publishing.py, cases.py 312, venue.py, challenge.py, history.py, archive_check.py and integration.py UX-Instinct-v2.17.73-candidate.zip. All 184 tests, 58 unit wording probes and 17 temporary installation checks passed. No global installation. The manual example is not a generated-app trial of this reminder.

SHA-256 609106520b0e1e7b707cf8c15485866f6f98bb816da836cc0c06ae8707f17484.
