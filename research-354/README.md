# UX Instinct 2.17.88 candidate

[Local package](UX-Instinct-v2.17.88-candidate.zip) · [Prompt cases](../research-352/README.md) · [Previous model study](../research-350/README.md) · [Send repair](../research-353/README.md)

Recognizes more ways to describe manually dragging and rotating hinged parts. Excludes an observed automatic movement false positive. The cue now calls for direct Send click handling in sandboxed forms. The longest tested combination with queued chat, attachments and threading uses 1,420 of 1,450 characters. The automatic inline hook remains optional and the package is not globally installed.

Run prepare.py, build.py, python -m unittest discover -s release, exercise.py, integration.py UX-Instinct-v2.17.88-candidate.zip and history.py. The package passed 202 unit tests, 13 integration examples and 4 exclusion cases. All 81 earlier prompts retained identical output. The 32 newly added phrasing examples passed after tuning. This is regression coverage. New model generations are needed to assess skill behavior beyond the fixed Pinwheel prompt. The previous blind gallery uses 2.17.87.

SHA-256 ffcaa52f2831e8be131a19fe2180aa016d18d485099b280d7683295658f00ec9
