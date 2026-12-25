# UX Instinct 2.17.34 candidate

This local candidate adds writing cues for observations, meeting minutes, liner notes and exhibit, artifact or object captions. It recognizes additional message recipients and third-person reordering. A gallery manager with explicit image browsing retains its gallery route. There is no global installation.

The Airshift hook response remains byte-for-byte identical to the one tested in study 170. That benchmark tested 2.17.33. We have not generated new apps with 2.17.34.

## Checks

* All 126 packaged unit tests passed. Temporary installation, automatic activation and removal passed for 13 briefs and four exclusions. Median local hook call took 213.5 ms.
* Seven existing coverage groups were unchanged. Both 32-case transfer sets, the 24 gallery cases and the 32 sortable variants passed.
* The study 171 development set reached 20/20. The follow-up fresh.py test matched 16/16 routing expectations including retaining image browsing. These are small synthetic tests written by the evaluator.
* The full behavior and design review remains at [Airshift](http://127.0.0.1:48731/170/Review). The revision comparison is [available separately](http://127.0.0.1:48731/170/Revision).

Run build.py in this folder with neighboring studies available. Run fresh.py, sort_matrix.py and coverage.py to reproduce routing tests. The archive contains the two router copies, supporting knowledge base and tests. No user votes are bundled.
