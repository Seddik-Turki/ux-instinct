# UX Instinct 2.17.74 candidate

[Candidate package](UX-Instinct-v2.17.74-candidate.zip) · [Linked-tab evidence](../research-316/README.md) · [Manual repair](../research-317/README.md)

The compact local editing cue now asks agents to sync clean focused fields across tabs when the reminder fits. The continuity reference covers clean versus changed state, revision ancestry, pending composition, preserving selection and retiring stale undo history. The initial shorter wording lost two constraints and failed four checks. first.log preserves that failure. The final wording preserves the native history scope and sent-message instruction.

Use build.py with the frozen 2.17.73 archive in study 312. Run units.py, python -m unittest discover -s release, probe.py, publishing.py, cases.py 318, venue.py, challenge.py, history.py, archive_check.py and integration.py UX-Instinct-v2.17.74-candidate.zip. All 185 tests and 17 temporary installation checks passed. The 58 unit wording cases and the existing routing suites passed. 29 of 81 archived briefs changed, all within 1,450 characters. Kiln receives 1,444 characters.

The blind apps in 316 were generated with 2.17.70. Study 317 is a manual repair. This candidate has package and routing evidence only. No global installation.

SHA-256 ffd6468f6ace369248bc428ea0bd658625865fc291e6f4223b425a8201856032.
