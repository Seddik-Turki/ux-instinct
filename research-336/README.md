# Output instructions and threaded chat · 2.17.81
[Package](UX-Instinct-v2.17.81-candidate.zip) · [Initial study](../research-335/protocol.md) · [Follow-up](../research-337/protocol.md)

The frozen Flytower brief ends with a code-only reply instruction. Version 2.17.80 interpreted reply as a request for conversation threading and bypassed combined scene checks. This version removes output-format phrases only when deciding whether threaded chat is needed. It retains explicit reply buttons and quote navigation. The inline response grew from 571 to 1,051 characters on the exact same prompt. Both remain within the 1,450 character cap.

Run python build.py against 334, python -m unittest discover -s release and python integration.py UX-Instinct-v2.17.81-candidate.zip. Local results include 192 tests, 13 installation briefs, four exclusions and no changes across 81 historical prompts. The follow-up reuses controls and is a development test. Automatic activation does not establish that the model implemented the behavior. No global installation.

SHA-256 6361ab296ef03faa69ad05a62085a5ca3acbc0ed9168f24d93dd6b0d115f65a6.
