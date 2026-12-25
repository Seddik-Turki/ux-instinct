# Relay · cross-tab delivery

[Try the four blind pairs](http://127.0.0.1:48731/403/Review) · [Previous study](http://127.0.0.1:48731/400/Review) · [First study](http://127.0.0.1:48731/398/Review)

Edit all three fields, return to the introduction and use Undo. Use Link tab for a second composer on the same practice data. Full screen retains edits. The arrow opens a separate clean copy. Submit saves locally. Replay includes Repeat delivery and Newer writing. Vote before reading results.

## What changed

The 2.18.4 candidate reminds the agent to identify a draft across tabs, check at commit and retire the exact sent revision even when focused. See research-401 for the differential diagnosis. Four new builds, two each with Astra 6.3 and Sol 6.2, automatically received the frozen hook output. Same prompt, same original four controls, no tool use or rerolls. This is a targeted retest on a known case. Controls and their original recordings were reused. The two additional delivery workflows ran separately on all twelve unique builds. Results describe this local simulation and do not establish that the skill generalizes. No human design choice is inferred.

| Browser result out of four | Controls | 2.18.3 | 2.18.4 |
| --- | ---: | ---: | ---: |
| Undo affects only the introduction after editing all three fields | 0 | 4 | 4 |
| Both prose fields in both stories recovered | 4 | 4 | 4 |
| Both drafts recovered on close | 3 | 4 | 4 |
| Remote delivery reflected and shared draft cleared in original tab | 0 | 2 | 4 |
| Intentional retyping adds one more copy after retry check | 4 | 4 | 4 |
| Newer draft recovered after second tab checks older text | 2 | 3 | 4 |

In 2.18.3 both Sol outputs offered a stale retry. One created a second copy. In another test, that same build switched from old to newer text at click and delivered the newer text. Two controls showed a message that was subsequently lost on reload. See methods.md and delivery.csv for limits and exact sequences.

In 2.18.4 none offered stale retry. Three already showed newer text before the attempted old Send, so that click was skipped. The other received the old click without delivering either draft. The earlier text was still visible in that tab at the next snapshot. All four retained the newer unsent draft after reload. Across eight additional pairs of synthetic clicks 0–6 ms apart each fresh tab showed one copy. The six comparable control trials also showed one. The other two lacked a shared draft. These counts cannot detect overwrites of identical messages.

Mean input/output tokens were 18,201/12,268 in controls and 18,496/16,661 with this candidate. The revised builds used 295 additional input tokens and about 36% more output. See usage.csv. Candidate remains local and uninstalled.

Inspect protocol.md, methods.md, audit.csv, delivery.csv, checks/ and race/. Repeat by running the corresponding scripts in fresh directories with the same frozen artifacts. The live gallery is intentionally immutable.

Use gallery 403. The initial 402 preview had a nested sandbox incompatibility with Web Locks. The revised gallery uses the same native artifacts. See ../research-403/README.md for verification and the teardown exception.
