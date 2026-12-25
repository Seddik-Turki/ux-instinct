# UX Instinct 2.17.54 candidate

[Local archive](UX-Instinct-v2.17.54-candidate.zip) · [Evidence from earlier builds](http://127.0.0.1:48731/241/Review)

When local text and chat editors share a project, test an unchanged save and a changed save while chat has a draft or pending Redo. Commit only changed fields. Keep the existing isolation, input composition, offline delivery and keyboard safeguards. The continuity reference includes the full sequence. Inline text targets the local standalone editor branch.

All 400 known prompt variants retained the new cue including 320 mixed-direction prompts. Maximum 1,449 characters. Regression checks passed 158 unit tests, 82 mixed cases, 45 venue cases, 28 offline cases and 13 integration prompts with four exclusions. The translation suite remains 53/54. Its expected exclusion for revising translation notes conflicts with a plausible reading of notes as editable prose, so the result is recorded without changing its label.

This candidate is uninstalled. No fresh app generation or user vote has evaluated this change. The Floret data motivated the check and belong to an earlier version.

Run build.py against the pinned study 239 archive, python -m unittest discover -s release, then check.py. SHA-256 648CE782AD327727B1F84481829916F8D32DFC5DC4674B3C1DAE8C56DA749AB7
