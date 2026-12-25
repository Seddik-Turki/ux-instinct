# Foldline · sending after an interruption

[Try the original apps](http://127.0.0.1:48731/376/Review) · [Two skill versions](http://127.0.0.1:48731/377/Review) · [Message traces](../research-378/summary.csv) · [Interaction scores](audit.csv) · [Angle measurements](limits/summary.csv)

Four new 2.17.94 generations, two each on GPT-6.2 Sol and GPT-6.3 Astra. The frozen automatic prompt hook supplied 1,292 characters. The brief and design conditions match 370. No explicit UX checklist in the brief and no companion design skill. The controls are the unchanged outputs from 365. The comparisons use one known brief. Outcomes on different drafts in a single app are dependent.

| Outcome | Alone | 2.17.93 | 2.17.94 |
|---|---:|---:|---:|
| Starts | 3/4 | 3/4 | 3/4 |
| Restore draft | 0/3 | 3/3 | 3/3 |
| Restore and click Send | 0/3 | 2/3 | 3/3 |
| Restore and press Enter | 0/3 | 2/3 | 3/3 |
| Edit restored draft, send and reopen cleanly | 0/3 | 3/3 | 2/3 |
| Second tab sends, first retains newer edit | 0/3 | 2/3 | 3/3 |
| Independent Undo and Redo in notes and chat | 0/3 | 3/3 | 3/3 |
| Grouped arrow movement | 0/3 | 3/3 | 3/3 |
| Return after orbit | 2/3 | 3/3 | 3/3 |
| Exact return at both plan limits tested | 1/2 | 3/3 | 3/3 |

After startup, denominators use operating apps. The last row needs a working plan view. All three running new apps kept their notes and drafts across abrupt close, cancelled plan drags correctly and handled resize. Each applied the limit to the displayed angle after accumulating raw motion. The edited message failure posted once but revived the original draft on reopening. Controls lost drafts before sending. Their zeros measure failure of the complete workflow. They did not attempt to send a missing draft.

One Astra generation stopped before initialization because the storage prefix and projection function shared an identifier. This also happened in a separate Astra run in 370. The unassisted Sol failure and Astra control with unresponsive Plan and Send buttons remain. No repairs or quality retries contribute to the table. Average output tokens were 20,367 assisted and 16,642 unassisted. Five initial screen checks flagged no overlaps, including on the nonfunctional shells. Visual preference remains unmeasured.

The 800 replay checks covered 50 stages per build at two viewport sizes. Native browser results are separate from the sandboxed practice views. Fullscreen keeps the live app. New tab opens an isolated copy. Link tab shares practice state. Ballot tests used temporary storage. The screen and ballot tests explicitly expect the recorded duplicate declaration on the first pair. Run audit.py --live, limits_report.py and study 378 report.py for verification.
