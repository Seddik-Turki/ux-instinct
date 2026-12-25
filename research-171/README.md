# Transfer of editing and chat guidance

The twenty prompts were written after 2.17.33 was frozen. Ten describe editing text with chat and manual reordering. Ten should avoid the combined editing cue. The check reads the automatic inline response and counts a hit when both focused-field history and sent-message protection are present.

| Candidate | Relevant | Unwanted activations | Keyboard move cue for relevant cases |
|---|---:|---:|---:|
| 2.17.32 | 0/10 | 0/10 | 0/10 |
| 2.17.33 | 6/10 | 0/10 | 6/10 |
| 2.17.34 | 10/10 | 0/10 | 10/10 |

The last row is a development result because the four misses informed the revision. This measures routing only. Run python test.py 160 168 172 to reproduce.
