# Foldline · cabinet workshop

[Original blind comparison](http://127.0.0.1:48731/365/Review) · [Working pair with startup repair](http://127.0.0.1:48731/369/Review) · [Door stop repair](http://127.0.0.1:48731/367/Review) · [Machine scores](audit.csv)

Two GPT-6.2 Sol and two GPT-6.3 Astra generations per arm. Same product brief. No explicit UX criteria in the brief and no companion design skill. Version 2.17.92 automatically supplied a 1,241-character cue to all four assisted generations. The workflow and hinge geometry were new. The wording about dragging doors was known to the activation tests. This is a small development sample.

| Test | No skill | With skill |
|---|---:|---:|
| Startup | 3/4 | 4/4 |
| Independent Undo and Redo in notes and chat | 0/3 | 4/4 |
| Reopen with unsent chat draft | 0/3 | 4/4 |
| Recover notes | 3/3 | 4/4 |
| Button sends | 2/3 | 4/4 |
| Enter sends | 3/3 | 4/4 |
| Grouped arrow adjustments | 0/3 | 4/4 |
| Plan view available | 2/3 | 4/4 |
| Plan view drag within five degrees of 32° | 2/2 | 4/4 |
| Plan view drag Undo and Redo | 0/2 | 4/4 |
| Plan view Escape, release, reload | 0/2 | 4/4 |
| Resize during plan drag | 1/2 | 4/4 |
| Orbit then drag and return | 2/3 | 1/4 |

Counts below startup use operable builds. Plan gesture scores only include working plan views. Blank fields in the CSV indicate unavailable probes. One unassisted viewer stopped at startup because three mesh calls passed color values in place of a transform. The other unavailable plan view had duplicate SVG and button IDs for Plan and Send. Clicking Plan stayed in perspective. The Send button stayed disabled although Enter posted the message. collision.py verifies this. Its perspective captures are labeled. Original failures were retained. No quality retries.

The resize test checks the resize jump separately from the response to moving two pixels. The three assisted oblique misses returned 13°, 20° and 64° from the start after hitting a stop. The same paths returned exactly after a local repair on each original in research-367. This repair is excluded from model scores. All eight initial layouts passed a coarse five-width screen check, including the nonfunctional shell. This says nothing about visual preference. Mean generated tokens were 16,642 unassisted and 20,563 assisted.

Use audit.py --live with Playwright and Pillow to verify the stored evidence. The startup failure is reproduced explicitly in a standalone tab. The small sample and use of simulated local persistence limit generalization.
