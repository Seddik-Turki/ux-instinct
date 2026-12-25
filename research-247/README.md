# UX Instinct 2.17.56 candidate

[Local package](UX-Instinct-v2.17.56-candidate.zip) · [Drag comparisons](http://127.0.0.1:48731/245/Review) · [One local adjustment](http://127.0.0.1:48731/246/Review)

The existing manipulation guidance now asks the developer to recalculate the grab offset at the previous pointer when the viewport changes, or cancel without committing. Test release while stationary and after another two pixels of travel. The interactive scenes section of the continuity reference describes the calculation, camera dependency, Undo and cancellation.

The two extended 3D planner prompts each use 1,439 characters, previously 1,443. Their design reminder was shortened and the existing pointer ownership, contrast, text layout, local recovery and arrow behavior retained. The named layout and spatial snapshot tests were updated only for the intended copy change. Two new tests cover relevant planners and exclusions. Both Floret and Nightjar produce byte-identical guidance to 2.17.55. Nightjar remains frozen on that earlier package.

Verification passed 163 unit tests, 13 integration prompts plus four exclusions, 184 editor cases, 28 additional prompts, 400 mixed language and feature combinations, 82 mixed cases, 45 venue cases and 28 offline checks. The translation set remains 53/54 with the known notes ambiguity. Cases were used during development and are correlated. This release has no new generated-app outcome data. It is uninstalled.

Use build.py with the pinned study 243 archive, then python -m unittest discover -s release. SHA-256 B7250F65E0A65884BF8B525C0997F495EC209CF1258131F8E2C14C2130DA0425
