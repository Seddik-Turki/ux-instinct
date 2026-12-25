# Relay · independent histories

[Review four pairs](http://127.0.0.1:48731/400/Review) · [Earlier Relay round](http://127.0.0.1:48731/398/Review). Submit saves locally. Full screen preserves the app. The arrow opens a fresh independent tab. Link tab shares a side's practice data. Vote before reading the findings.

## Scope

Two new builds each from Astra 6.3 and Sol 6.2 on the identical synthetic Relay newsroom brief. The experimental 2.18.3 inline hook activated automatically. No manual guidance, tool calls, design add-on or rerolls. Controls and their recordings are unchanged from 398. This is a targeted repair on a known prompt. Returning reviewers may recognize controls. The experiment cannot establish broader effects, distinguish sampling variance from cue effects or measure visual preference.

| Edge check | Original controls | 2.18.2 | 2.18.3 |
| --- | ---: | ---: | ---: |
| Immediate intro Undo | 4 | 4 | 4 |
| Refocus intro and Undo only that edit | 0 | 0 | 4 |
| Both prose fields in both stories recovered | 4 | 4 | 4 |
| Both chat drafts recovered after tab close | 3 | 4 | 4 |
| Delivered once and empty composer in original tab after second tab sends a shared draft | 0 | 4 | 2 |

All denominators are four. The cross-field test types in the introduction, script and chat, then clicks back into the introduction and uses Ctrl+Z. The revised four changed only the introduction and restored all values on Redo. Native tests were run offline in Edge. See probe.py, audit.py, audit.csv and the first study's methods. An immediate tab closure tests browser recovery, not a power failure. A missing draft is retyped before a distinct delivery check.

## Outstanding messaging risk

Both revised Sol builds presented an active Send button with stale text even 3.2 seconds after remote delivery and after blur. In a separate test we clicked Send again while the stale message remained. The first Sol app recorded a second copy that persisted after reload. The other kept one. Both revised Astra apps retired the composer text promptly. See stale.py and the four stale.json records. This follow-up is separate from the single-send test. Do not infer that every duplicate is prevented in other workflows.

Mean reported input/output tokens per app were 18,201/12,268 for controls, 18,454.5/16,584.5 for original assistance and 18,460.5/17,405.25 for revised assistance. The latter represents 259.5 more input tokens and about 42% more output than controls. See usage.csv. The rule is frozen in research-399 and has not been installed globally.

Live QA passed all eight full screen transitions, eight independent tab checks including Send, and 336 replay image and caption checks at two widths. Disposable ballot tests passed for partial submission, updates, persistence, flags, failure and retry. See steps.py, allFull.py, live_tab.py and ballot_test.py.
