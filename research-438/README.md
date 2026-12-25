# Sending a recovered draft

[Open the previous and revised skill comparison](http://127.0.0.1:48731/437/Revision). Choose Replay tests, then Follow-up · Click Send or Follow-up · Press Enter. [Try the matched prototype](http://127.0.0.1:48731/439/Review) to isolate the button change.

All eleven working Wings apps recovered the draft after a fresh visit in both trials. Ten sent by click. A different set of ten sent by Enter. The remaining Enter trial inserted a newline in a multiline field, which can be intentional. No successful send resurrected the previous message during the two Undos or Redo. All twenty successful paths retained one sent copy and only the new draft after reopening.

| Condition | Working apps | Click sent | Enter sent | Enter inserted newline |
|---|---:|---:|---:|---:|
| Plain | 3 | 3 | 2 | 1 |
| 2.18.13 | 4 | 4 | 4 | 0 |
| 2.18.14 | 4 | 3 | 4 | 0 |

The failed click left the original draft untouched. Its embedded editor allows scripts and blocks form submission. The browser logged that it refused the form. A prior fresh-composer test showed the same outcome. The prototype uses a direct click handler without changing frame permissions.

This is a follow-up on the same apps, including the example that motivated it. Treat the results as diagnostic. One plain build failed before any interaction. Its startup failure is covered separately in study 437. See protocol.md and summary.csv. Run paths_test.py with Playwright and Edge. Run send_paths.py in study 437 to check the source and screenshot hashes and regenerate the summary.
