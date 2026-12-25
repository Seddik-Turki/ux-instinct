# Directed checks · read after voting

[Blind comparison](http://127.0.0.1:48731/530/Review) · [Study protocol](protocol.md)

All 16 requests returned complete apps with two attempts per model, brief and condition, no rerolls and no command traces. The automatic inline guidance came from version 2.18.40. The control received only the synthetic brief. No design skill was added. The supplied guidance was selected by the host, which means this study cannot measure independent skill discovery. All 48 opening captures matched the generation pipeline. The test programs ran on separate copies with no changes to the trials or submitted ratings.

## Findings so far

Each cell counts builds passing out of two for the stated model and condition. Counts describe specific tasks. They cannot establish design preference or prove that another design skill will work well with this one.

| Directed task | Sol plain | Sol guided | Astra plain | Astra guided |
| --- | ---: | ---: | ---: | ---: |
| Both panel sliders move one at a time and reverse | 2 | 2 | 2 | 2 |
| Both panel sliders group a held arrow into one undoable move and redo it | 0 | 2 | 0 | 2 |
| Model fits on screen with either focused slider at 680 × 360 | 0 | 2 | 0 | 2 |
| All four lines of chat survive resizing | 2 | 2 | 2 | 2 |
| Send from landscape on first center click without scrolling | 0 | 1 | 2 | 2 |
| Full final draft line, Send and a thread message visible together | 0 | 1 | 0 | 1 |
| Cancel a held Send when another tab replaces the draft | 0 | 2 | 0 | 2 |
| Cancel even if another tab changes the draft back to the same words | 0 | 2 | 0 | 2 |
| Keep a held Send when the draft is unchanged | 2 | 2 | 2 | 2 |
| Undo and redo a single inserted draft without reviving sent text | 0 | 2 | 0 | 2 |
| Extended character typing history check | 1 | 2 | 2 | 2 |

### Visual trade-offs

The guided views kept the object in view during angle changes, although one model became small, one right panel was heavily foreshortened and a toolbar touched the top of the product in another. One plain view retained part of the object and three scrolled it away. This check describes framing. It does not measure beauty or establish a better product photograph.

All eight chats retained the draft and focus through rotation. Three put the composer below the visible area. Two kept the draft but squeezed the conversation down to a pin or date. One clipped the bottom of the final line. Only two showed all three together. The next chat change should test available viewport height and the final line together with a readable message after reflow. Avoid adding more headers or permanent controls.

### How to read the checks

- [Landscape records](directed/landscape.csv) and [screenshot observations](directed/visibility.csv) cover two native range inputs per app. One app also provided interactive handles. These were excluded from the two-slider denominator. An object in view can still have a nearly edge-on side. These are manual observations after generation with condition visible to the analyst.
- [Chat records](directed/chat.csv) and [visual notes](directed/chat-visibility.csv) separate a successful delivery from a nine-point hit test. The room check used a text locator without independently confirming the active room. It is excluded from the table. The fixed-length typing column is not reliable for character-by-character history. history.py separately traversed up to 12 undo and 12 redo actions. One plain app brought a previously sent draft back.
- receipts.py checks all generation receipts, recorded instruction hashes and opening image hashes. directed.py reused the earlier offline Edge interaction routines on isolated copies. Checks cover keyboard movement, draft resizing, editing and cross-tab behavior. They do not cover every planned drag, save, orbit, material, reaction or zoom task. Contrast comparisons remain separate until blind voting. No human preferences are included here.
