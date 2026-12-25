# Glasshouse · Nursery log

[Previous vs revised](http://127.0.0.1:48731/142/Revision) · [Blind comparison](http://127.0.0.1:48731/142/Review)

Glasshouse routing retest. Freeze 2.17.26 on the same brief as study 139. Four new assisted builds on Astra 6.3 and Sol 6.2, two runs each at medium reasoning. Use the hook output inline. No additional design skill or quality retries. Historical comparators from 139 match model and ordinal. This is targeted development on a repeated prompt.

Retain the original combined endpoint from study 139, including the simultaneous editing requirement. Report simultaneous tests separately when dialogs preclude them. For all layouts also require the sequential edit and reopen test, both fields across tabs, an offline send with a new draft protected, and safe recovery of two intentional identical sends in the first conversation, a separate send and unsent draft in the second, after closing offline. Count success on that combined recovery outcome separately. Preserve both interactive comparisons. Report changed layout choices, design judgments separately and the different instruction delivery paths.


| Test | Without | 2.17.25 | 2.17.26 |
|---|---:|---:|---:|
| App started | 4/4 | 4/4 | 4/4 |
| Undo and redo care instructions with existing draft | 4/4 | 4/4 | 4/4 |
| Both edits after saving care instructions | 4/4 | 4/4 | 4/4 |
| Both edits after increasing quantity | 4/4 | 4/4 | 4/4 |
| Switch batches and return | 4/4 | 4/4 | 3/4 |
| Both changes on reopen | 2/4 | 4/4 | 4/4 |
| Notes across tabs | 3/4 | 4/4 | 4/4 |
| Draft across tabs | 2/4 | 4/4 | 4/4 |
| Both across tabs | 1/4 | 4/4 | 4/4 |
| Offline send delivered once | 4/4 | 4/4 | 2/4 |
| New unsent text survives reconnect and reopen | 2/4 | 4/4 | 2/4 |
| Keyboard history in both fields | 0/1 | N/A | 4/4 |
| Browser history in both fields | 0/1 | N/A | 4/4 |
| Empty care instructions history leaves chat alone | 0/1 | N/A | 4/4 |
| Tab forward and back | 0/1 | N/A | 4/4 |
| Keep IME preedit local | 1/1 | N/A | 4/4 |
| Quantity arrows and draft | 4/4 | 4/4 | 4/4 |
| Combined behavior | 0/4 | 0/4 | 2/4 |
| Combined including pointer access | 0/4 | 0/4 | 2/4 |
| Send reachable at all heights | 4/4 | 4/4 | 4/4 |
| Total clear at all heights | 4/4 | 4/4 | 3/4 |
| Combined with all heights | 0/4 | 0/4 | 2/4 |
| IME privacy and reload | 0/4 | 4/4 | 4/4 |
| Narrow screens | 4/4 | 3/4 | 4/4 |
| Combined with IME and narrow screens | 0/4 | 0/4 | 2/4 |
| After Send via keyboard | 0/1 | N/A | 2/4 |
| After Send via browser | 0/1 | N/A | 2/4 |
| Single undo and redo restores typed draft | 1/1 | N/A | 2/4 |
| Plus independent care instructions Undo | 0/1 | N/A | 2/4 |
| Close while offline and reconnect | 2/4 | 4/4 | 2/4 |
| Sequential edit, save, quantity and reopen | 2/4 | 4/4 | 4/4 |
| Recovered care, draft, quantity and price | 2/4 | 4/4 | 4/4 |
| Recovery across layouts | 1/4 | 4/4 | 2/4 |
| Chat after Send without simultaneous care editing | 0/4 | 0/4 | 2/4 |

## Interpretation

All four revised builds allowed editing prose and chat together. Seven of the eight comparison builds opened care in a dialog. Both earlier and revised skill groups recovered all four values after a sequential edit. Simultaneous testing favors layouts that expose both editors. Do not infer that opening a dialog is itself a UX failure. N/A means that test could not run.

Each revised build passed both kinds of independent history, quantity arrows, the two-tab recovery task, the narrow phone check and confirmed input recovery. Both Astra builds completed the full endpoint. Both Sol builds received a trusted click on Send but failed to deliver it. Despite the improved independent histories, the cross-layout recovery outcome declined from four to two. This candidate should not be promoted on these results. Two runs per model do not establish a model ranking.

The original Sol run one used a form in a scripts-only sandbox. Edge blocked submission. Its floating editors also covered the total and some background navigation. The harness switched batches through the editors' own selectors once opened. In Sol run two the embedded editor rejected a command from the correct parent because its URL origin differed from the origin inherited by the document. Both repairs were verified separately in study 143. The original scores stand. A trusted click proves pointer access only. Both Chat after Send failures started with failed delivery, so neither isolates a Redo defect.

Tests run on original apps in an offline browser context at a synthetic HTTPS origin. The review frames have opaque origins, so message behavior in the live gallery can differ, particularly in Sol run two. Use the recorded transcript step for that case. For the split editors choose Edit batch and Crew chat again after Reopen. The first live check looked for the field too early. Its logs were retained and the affected panels replayed after opening both editors. Prior invalid selector attempts were retained. Both comparisons share the same four revised outputs. No real ballots included.

Study 139 gave the earlier builds the hook fallback after local command failures. In this study the hook returned the complete instruction text directly. The result combines the changed routing and changed delivery. No additional design skill. Reproduction scripts reference adjacent studies.
