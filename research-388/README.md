# Canopy · original blind benchmark

[Review four pairs](http://127.0.0.1:48731/388/Review) · [Method](methods.md) · [Scope](protocol.md) · [Per-app results](report.csv) · [Action measurements](results.csv)

GPT-6.3 Astra and GPT-6.2 Sol each produced two pairs on a new synthetic greenhouse configurator. All eight started. Version 2.17.97 routed the brief to a generic cue with 538 characters that missed angular editing. The brief prohibited tools so the embedded command was never executed. These are results for automatic activation as delivered. The revised context is tested separately in round 390. No extra design skill or UX prompt instructions were used.

* All eight moved Fern by direct drag. Zero restored it on Escape and kept it restored through release and reload. Zero undid a committed drag. All eight moved from 20° to 25° on a held key but stayed at 25° on Undo. Two taps reached 22° and stayed there on Undo. One app could not open chat so its isolated angle measurements do not count as a successful combined task.
* All eight passed immediate planting edit Undo and Redo (local_edit.py). Among seven that could switch to chat, none undid the plan edit after returning to the field. In two the chat draft changed instead. In five neither changed. One of those five required an explicit Save to switch out of an edit dialog. Its history after reopening is not directly comparable to uninterrupted native editing.
* All four controls lost the chat draft after immediate close. Three of four assisted builds reopened with the entire draft. One assisted app could not enter chat because an SVG symbol and the panel both used id=chat. No repair was applied. Unavailable cases are blank in report.csv. The other seven kept the plan, sent once and showed one message and an empty composer through Undo and reload. Missing drafts were explicitly retyped for this separate Send test.
* At three widths the only DOM clipping flag was an intentionally hidden description. No judgment of visual preference follows from these tests.

QA verified 45 replay frames on each side of four pairs at two widths (720 checks), eight fullscreen and eight independent viewports including reproduction of the unreachable chat, plus an isolated ballot exercise. See revision-checks.json, tabChecks.json, allFull.json and fullscreen-check-388.json. The gallery is frozen.

Diagnostic only. isolate.py renamed the conflicting SVG symbol and its use reference in a separate copy. That alone made the conversation accessible, restored the complete draft and preserved the planting plan. Sending, Undo and reload all left one copy with a cleared composer. See icon-test/check.json. This copy is excluded from all counts and the public-facing comparison.
