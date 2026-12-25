# Waxwing · Two tabs editing one draft

[Open comparison](http://127.0.0.1:48731/183/Review)

The eight original apps from 173 run offline in Edge. Begin composing in one tab. In a second tab replace the same album draft. Cancel or confirm in the first tab. Close the second then the first. Open a fresh tab and inspect the draft. Repeated in fresh contexts on the same builds. The replay shows the first measurement.

| Action | Version | Excluded preedit | Recovered remote on cancel or stored both on confirm | Composite | Repeat | Selected alternate |
|---|---|---:|---:|---:|---:|---:|
| cancel | Without | 2/4 | 0/4 | 0/4 | 0/4 | — |
| cancel | 2.17.34 | 4/4 | 4/4 | 4/4 | 4/4 | — |
| confirm | Without | 2/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| confirm | 2.17.34 | 4/4 | 3/4 | 3/4 | 3/4 | 1/4 |

Composite requires inheritance of the initial draft, uninterrupted composition, no sampled preedit in storage, no observed send, and either the newer draft on cancel or both text fragments in storage on confirm. Fragments could be in history. Only the final column demonstrates selecting a second version via a visible select in the repeat. Other recovery paths could exist. The alternative was selected in one build. The apps were generated for an earlier brief and were never prompted for this scenario.

Edge CDP marks the composition end event untrusted. This simulation does not cover every real IME. One editor replaced its input and discarded the audit array. We repeated that probe with event logging independent of the element. An initial navigation timeout in the repeat was also rerun. Original app files are unchanged. Live previews are independent. Both widths passed 160 replay row checks in total, 16 live typing checks and disposable ballot tests.

Reproduce with neighboring folders available. Use probe.py and repeat.py with the desired model and arm substring, compare.py for the page, then check_sequence.py, ballot_test.py, live.py Review and report.py.
