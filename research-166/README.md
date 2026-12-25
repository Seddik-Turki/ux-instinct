# Closing an offline tab after typing

In each of the 12 Plinth builds from study 163, go offline and type Mount at 174 at 52 ms per character. Close the tab immediately after the final keyboard operation, or wait one second. Open a fresh tab in the same isolated browser context. Count a pass only if the exact draft appears in the original exhibit and the text does not appear in its conversation.

| After typing | Without | 2.17.30 | 2.17.32 |
|---|---:|---:|---:|
| Immediate close | 3/4 | 4/4 | 4/4 |
| Wait one second | 3/4 | 4/4 | 4/4 |

One attempt per condition on each build in Edge. Automated tab closure is not an operating system crash. The immediate case includes browser and automation overhead. These checks are exploratory and do not alter the original scores. Reproduce using close.py and report.py with adjacent studies. The [interactive comparison](http://127.0.0.1:48731/163/Review) supports manual testing. Reopen there uses simulated storage, so timing can differ.
