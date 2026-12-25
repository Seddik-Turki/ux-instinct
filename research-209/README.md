# What does Undo restore after Send?

[Blind comparisons and recordings](http://127.0.0.1:48731/209/Review) · [Per-build observations](results.csv)

Send Signal 419 online. In the composer enter Amber 715. Undo twice and redo twice. The composer should follow empty → Amber 715 → empty → empty → Amber 715 → Amber 715. Check the transcript contains exactly one sent marker, no private marker, and focus remains in the field after typing. Each method ran in its own fresh Edge context.

| Archived group | Shortcut passes | Browser command passes | Doubled sent text in composer, each method |
|---|---:|---:|---:|
| Unaided | 0/12 | 0/12 | 12/12 |
| Earlier fallback | 0/8 | 0/8 | 8/8 |
| Full editor guidance | 12/12 | 12/12 | 0/12 |

All 32 retained one transcript copy without exposing the private marker. The doubled text appeared in the draft. A delivery counter alone would miss it.

The gallery presents the 12 matched pairs. The eight fallback builds appear in the data only. Study 195 used 2.17.40 and fallback 2.17.39, study 197 used 2.17.41, and study 203 used 2.17.43 and fallback 2.17.42. This retrospective probe reuses designs and related tasks. The two methods measure the same apps. These results concern this sample and do not predict preference or guarantee safe behavior on other prompts.

Run archive_test.py once per source study number, then results.py. The original HTML supplies the measurements. Preview storage is simulated. Gallery checks covered 576 replay rows, mobile and desktop panel presence, and a disposable submission including updates, reload and retry.
