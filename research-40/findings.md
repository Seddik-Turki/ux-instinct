# Round 40 · Results and limits

| Both widths | General | 2.12.2 | 2.13.0 |
| --- | ---: | ---: | ---: |
| Messaging | 4/8 | 6/8 | 7/8 |
| Editor | 8/12 | 12/12 | 9/12 |
| Primary total | 12/20 | 18/20 | 16/20 |
| Enter at 390 px, supplemental | 4/4 | 0/4 | 4/4 |

Three editors started successfully and passed all primary editor checks. One Sol revision missed a closing brace in its storage listener. The original has been retained. Both Node parsing and Edge startup confirmed the failure. The startup digest and error are in startup.json. Raw outcomes retain missing observations. Overall results count the three affected tasks as failures. A guided Astra messenger kept the second draft across same-tab reload but missed fresh-tab recovery. The other three passed.

The candidate's initial screenshot was closer to the draft than the control in 15 of 16 comparisons. Median changed pixels were 1.71% with guidance and 10.97% without. Measurements include the nonfunctional output. Similarity cannot establish preference or usability. Across eight revisions per arm the average reported input was 23,401 with guidance and 23,126 without, including shared setup. Output averaged 5,245 and 4,717 tokens respectively.

## Concurrent editing outside the primary score

Two Astra revisions exposed a competing copy in navigation after both tabs closed. Both typing orders worked. The runnable Sol revision wrote separate conflict records to local storage and had no corresponding UI to open one. This is a recovery failure even though the text exists in storage. The other Sol revision never ran. Treat input orders as repeated observations of each app.

Use versions.csv to match conditions. Previous results come from the identical Round 38 drafts and controls. The replay has one draft per app. It motivates further tests for an accessible recovery action, reliable startup and the distinction between a temporary draft and a draft meant to survive reopening.
