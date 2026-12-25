# Does the next draft start before delivery?

A second Sol 6.2 build in [Side B](http://127.0.0.1:48731/212/Review) saved the composer correctly on blur. It waited 80 ms before writing the local outbox, leaving the old text editable in that interval. In all three original immediate tests, typing produced Signal 419Next paragraph. With a 150 ms pause it produced Next paragraph.

In delay.py a separate copy writes to the local outbox and refreshes the draft before the same wait. The submitted message and draft are still stored separately. Original app and scores are unchanged.

| Additional checks | Original | Local queue first |
|---|---:|---:|
| No deliberate pause | 1/2 | 2/2 |
| 35 ms pause | 0/2 | 2/2 |
| 150 ms pause | 2/2 | 2/2 |
| Online Send, shortcut history | 2/2 | 2/2 |
| Online Send, browser history | 2/2 | 2/2 |
| Controlled pending delivery | 0/2 | 2/2 |

The real time tests are sensitive to scheduling. In gate.py an in-memory timer gate holds just the 80 ms callback until the next sentence has been typed, then releases it. Both original runs kept the old text visible and appended to it. Both diagnostic runs kept exactly the new text, with one transcript copy. The gate tests the overlap mechanism, not the likelihood of it happening. These are repeated measurements of one app. They do not cover a failing local write or an actual remote delivery service.
