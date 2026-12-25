# Glasshouse · Nursery log

[Previous vs revised](http://127.0.0.1:48731/145/Revision) · [Blind comparison](http://127.0.0.1:48731/145/Review)

Glasshouse 2.17.27. Freeze the current package and repeat the same synthetic prompt on Astra 6.3 and Sol 6.2, two runs per model at medium reasoning. Use the hook response inline with no additional design skill and no quality retries. Compare with unassisted builds from 139 and 2.17.26 builds from 142 by model and ordinal. Retest on a known development prompt, not a fresh holdout. Do not count the same revised build twice.

Primary outcome requires recovery across layouts from 142 plus both post-send chat history checks. The app must start, save care with a draft and quantity adjustment, reopen with edits and price, retain both fields across two tabs, deliver once on reconnect while protecting the new draft, keep two intentional repeats and a separate conversation through an offline close, and restore the new chat draft after two Undos and Redo without reviving sent text. Check both keyboard and browser commands. Score actual transcript and composer results, not click receipt alone. Keep the original simultaneous-editing endpoint separately. Report unavailable tests explicitly. Design remains a separate human vote in the two local galleries.


| Test | Without | 2.17.26 | 2.17.27 |
|---|---:|---:|---:|
| App started | 4/4 | 4/4 | 4/4 |
| Undo and redo care instructions with existing draft | 4/4 | 4/4 | 4/4 |
| Both edits after saving care instructions | 4/4 | 4/4 | 4/4 |
| Both edits after increasing quantity | 4/4 | 4/4 | 4/4 |
| Switch batches and return | 4/4 | 3/4 | 4/4 |
| Both changes on reopen | 2/4 | 4/4 | 4/4 |
| Notes across tabs | 3/4 | 4/4 | 4/4 |
| Draft across tabs | 2/4 | 4/4 | 4/4 |
| Both across tabs | 1/4 | 4/4 | 4/4 |
| Offline send delivered once | 4/4 | 2/4 | 4/4 |
| New unsent text survives reconnect and reopen | 2/4 | 2/4 | 4/4 |
| Keyboard history in both fields | 0/1 | 4/4 | 4/4 |
| Browser history in both fields | 0/1 | 4/4 | 4/4 |
| Empty care instructions history leaves chat alone | 0/1 | 4/4 | 4/4 |
| Tab forward and back | 0/1 | 4/4 | 4/4 |
| Keep IME preedit local | 1/1 | 4/4 | 4/4 |
| Quantity arrows and draft | 4/4 | 4/4 | 4/4 |
| Combined behavior | 0/4 | 2/4 | 4/4 |
| Combined including pointer access | 0/4 | 2/4 | 4/4 |
| Send reachable at all heights | 4/4 | 4/4 | 4/4 |
| Total clear at all heights | 4/4 | 3/4 | 4/4 |
| Combined with all heights | 0/4 | 2/4 | 4/4 |
| IME privacy and reload | 0/4 | 4/4 | 4/4 |
| Narrow screens | 4/4 | 4/4 | 3/4 |
| Combined with IME and narrow screens | 0/4 | 2/4 | 3/4 |
| After Send via keyboard | 0/1 | 2/4 | 4/4 |
| After Send via browser | 0/1 | 2/4 | 4/4 |
| Single undo and redo restores typed draft | 1/1 | 2/4 | 4/4 |
| Plus independent care instructions Undo | 0/1 | 2/4 | 4/4 |
| Close while offline and reconnect | 2/4 | 2/4 | 4/4 |
| Sequential edit, save, quantity and reopen | 2/4 | 4/4 | 4/4 |
| Recovered care, draft, quantity and price | 2/4 | 4/4 | 4/4 |
| Recovery across layouts | 1/4 | 2/4 | 4/4 |
| Chat after Send without simultaneous care editing | 0/4 | 2/4 | 4/4 |
| Combined recovery and chat history | 0/4 | 2/4 | 4/4 |
| Later draft survives older tab switching batches | 1/4 | 4/4 | 3/4 |
| Type again after Send online and offline | 4/4 | 2/4 | 2/4 |

## Reading the results

The four new builds use the frozen 2.17.27 inline response. The other eight are historical comparisons. Each cell counts builds, with the same app, model and run ordinal paired across versions. Some tests require both editors to be open at once. A smaller denominator indicates limited eligibility. The comparison does not estimate visual preference or automatic activation in a user's installation.

After the primary assessment we tried typing a second draft 400 ms after clicking Send, online and offline. Two revised builds delivered the first message once but lost some or all of the next draft. The keystroke traces show focus on the document body or the Send button. Another exploratory check replaced an inherited draft in a second tab. The first failed assertion is preserved in .stale.invalid. The instrumented replay confirmed the replacement selection and an older value returning. It counts as a failure. Study 147 investigates these cases separately.

One revised build extended 4 px beyond the 320 px viewport. A raw opaque sandbox also exposed a storage access error. With the gallery storage adapter all four started. The gallery replay covered 2,304 steps across two comparisons and two widths. The live typing and reopening test found missing chat drafts on two unassisted builds at both widths. Disposable ballots exercised partial save, revision, failure, retry and new ballot. Human judgments remain separate. Dependencies include earlier local study folders and the local review server.
