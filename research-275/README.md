# Strata follow-up with 2.17.64

[Live comparison](http://127.0.0.1:48731/275/Review) · [Earlier fallback](http://127.0.0.1:48731/270/Review) · [Revision comparison](http://127.0.0.1:48731/277/Review) · [Combined data](../research-277/paired.csv)

Same uncoached museum brief and top two models. Two later generations per model using the complete 1,437-character automatic cue from the frozen candidate. No second command was needed for interaction guidance. Some other tool calls failed. Each control and its observations came unchanged from 270. This is a targeted follow-up after identifying the gallery ambiguity. The reviewer sees masked sides. The prompt is no longer unseen by the developers. Treat the numbers as regression evidence on one task.

| Test | Without | Earlier fallback | Revised |
|---|---:|---:|---:|
| Tab and Right move only the intended exhibit | 3/4 | 2/4 | 4/4 |
| Tab, Right, Undo, Redo | 0/4 | 2/4 | 4/4 |
| Inventory click, Right, Undo, Redo | 0/4 | 3/4 | 4/4 |
| Canvas click, Right, Undo, Redo | 0/4 | 4/4 | 4/4 |
| Keep position through resize | 0/4 | 0/4 | 4/4 |
| Keep position through two shifts | 0/4 | 0/4 | 4/4 |
| Hold and tap with two history steps | 0/4 | 1/4 | 4/4 |
| Recover last release after interrupted drag | 0/4 | 0/4 | 4/4 |

None of the four revised apps triggered the geometry checks for overlapping words in the measured states. Visual preference needs human votes. Median uncached input rose from 4,273.5 tokens without the skill and 5,590.5 with fallback to 13,824.5. Median output rose from 15,498.5 and 15,331 respectively to 20,513.5. These are whole-run costs. Prompt length alone cannot explain the changes.

Use reuse.py for the exact archived controls. See 270 for the same scoring workflow. The follow-up ran study.py with model suffix, show1 or show2, and nudge as arguments. The default full plan requires copied controls first. The 270 and 275 galleries remain independent. Review 277 combines the assisted builds for a direct comparison.
