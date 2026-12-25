# Glasshouse · Nursery log

[Previous vs revised](http://127.0.0.1:48731/150/Revision) · [Blind comparison](http://127.0.0.1:48731/150/Review)

Glasshouse 2.17.28. Freeze the current package and repeat the same synthetic prompt on Astra 6.3 and Sol 6.2, two runs per model at medium reasoning. Use the hook response inline with no additional design skill and no quality retries. Compare with unassisted builds from 139 and 2.17.27 builds from 145 by model and ordinal. Retest on a known development prompt, not a fresh holdout. Do not count the same revised build twice.

Primary outcome requires recovery across layouts from 142 plus both post-send chat history checks. The app must start, save care with a draft and quantity adjustment, reopen with edits and price, retain both fields across two tabs, deliver once on reconnect while protecting the new draft, keep two intentional repeats and a separate conversation through an offline close, and restore the new chat draft after two Undos and Redo without reviving sent text. Check both keyboard and browser commands. Score actual transcript and composer results, not click receipt alone. Keep the original simultaneous-editing endpoint separately. Report unavailable tests explicitly. Design remains a separate human vote in the two local galleries.

Study 150 adds a required next-draft test to that primary outcome. Click Send, wait 400 ms and type Iris 174 with no additional click. Verify the first message arrives once and the complete new draft stays unsent both online and offline through reconnection. Also report this endpoint alone. Keep the separate same-draft two-tab overwrite check exploratory. Retain the earlier comparisons unchanged.


| Test | Without | 2.17.27 | 2.17.28 |
|---|---:|---:|---:|
| App started | 4/4 | 4/4 | 4/4 |
| Undo and redo care instructions with existing draft | 4/4 | 4/4 | 4/4 |
| Both edits after saving care instructions | 4/4 | 4/4 | 4/4 |
| Both edits after increasing quantity | 4/4 | 4/4 | 4/4 |
| Switch batches and return | 4/4 | 4/4 | 4/4 |
| Both changes on reopen | 2/4 | 4/4 | 4/4 |
| Notes across tabs | 3/4 | 4/4 | 4/4 |
| Draft across tabs | 2/4 | 4/4 | 4/4 |
| Both across tabs | 1/4 | 4/4 | 4/4 |
| Offline send delivered once | 4/4 | 4/4 | 4/4 |
| New unsent text survives reconnect and reopen | 2/4 | 4/4 | 4/4 |
| Keyboard history in both fields | 0/1 | 4/4 | 4/4 |
| Browser history in both fields | 0/1 | 4/4 | 4/4 |
| Empty care instructions history leaves chat alone | 0/1 | 4/4 | 4/4 |
| Tab forward and back | 0/1 | 4/4 | 4/4 |
| Keep IME preedit local | 1/1 | 4/4 | 4/4 |
| Quantity arrows and draft | 4/4 | 4/4 | 4/4 |
| Combined behavior | 0/4 | 4/4 | 4/4 |
| Combined including pointer access | 0/4 | 4/4 | 4/4 |
| Send reachable at all heights | 4/4 | 4/4 | 4/4 |
| Total clear at all heights | 4/4 | 4/4 | 4/4 |
| Combined with all heights | 0/4 | 4/4 | 4/4 |
| IME privacy and reload | 0/4 | 4/4 | 4/4 |
| Narrow screens | 4/4 | 3/4 | 4/4 |
| Combined with IME and narrow screens | 0/4 | 3/4 | 4/4 |
| After Send via keyboard | 0/1 | 4/4 | 4/4 |
| After Send via browser | 0/1 | 4/4 | 4/4 |
| Single undo and redo restores typed draft | 1/1 | 4/4 | 4/4 |
| Plus independent care instructions Undo | 0/1 | 4/4 | 4/4 |
| Close while offline and reconnect | 2/4 | 4/4 | 4/4 |
| Sequential edit, save, quantity and reopen | 2/4 | 4/4 | 4/4 |
| Recovered care, draft, quantity and price | 2/4 | 4/4 | 4/4 |
| Recovery across layouts | 1/4 | 4/4 | 4/4 |
| Chat after Send without simultaneous care editing | 0/4 | 4/4 | 4/4 |
| Combined recovery and chat history | 0/4 | 4/4 | 4/4 |
| Later draft survives older tab switching batches | 1/4 | 3/4 | 4/4 |
| Type again after Send online and offline | 4/4 | 2/4 | 3/4 |
| Recovery, chat history and next draft | 0/4 | 2/4 | 3/4 |

## What the tests show

Three of four 2.17.28 builds kept the next draft online and offline, compared with two of four for 2.17.27 and four of four without the skill. All four new apps passed two-tab replacement of the same draft, up from three in 2.17.27. Study 151 added a separate immediate typing probe and a deliberate switch to the care editor. All twelve builds respected the deliberate switch. Each version has four samples from one development brief. Changes of one build are inconclusive. The automatic hook was run locally and its output supplied inline. This does not test independent model discovery. Some hosted tool calls failed. The four returned apps were tested as received.

The phone screenshots showed no obvious overlapping text at 390 px. The initial text range checks at 390, 600, 900 and 1280 px found no collisions or page overflow in the new builds. This is limited to visible text in the outer page. Visual preference remains a human judgment.

## Gallery limitations

The original-file tests run offline in Edge. The gallery embeds the apps in sandboxed panels, with storage and editor communication adapters. The harness recognizes two additional empty editor placeholders. One app required a message bridge for direct parent calls. A second needed the storage adapter inside the editor. The simulated environment can change timing and focus. On one app a focus failure reproduced twice standalone with a browser policy warning and did not reproduce in the gallery. Recorded steps use the original results. Study 153 tests a separate repair. The candidate from 154 has no generated-app result here.

Submit saves choices through the local review hub. Scripts use adjacent local research folders. No reviewer records are included.

Both galleries passed 2,432 recorded step checks in total, plus disposable ballot save, update, retry and new ballot tests. In the live blind comparison, both unassisted Sol apps lost their chat drafts on reopening at both widths. All four new builds retained both fields at 390 and 1280 px.
