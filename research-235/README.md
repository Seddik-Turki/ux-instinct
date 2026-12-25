# When focus changes during a keypress

[Open eight comparisons](http://127.0.0.1:48731/235/Review) · [Protocol](protocol.md) · [Per-app results](results.csv)

Hold Right in the scene name field, click the blue object in the inventory, wait for repeated keydowns, release and tap Right once. A repeated event from the text field should not start a movement. A new press should work.

These tests reuse existing builds from Orbit Hall (2.17.48) and Kiln (2.17.50). There are four builds in each arm per app. Treat these as follow-up tests rather than independent new generations.

| Desktop Edge behavior | Without | With |
|---|---:|---:|
| Native text caret moved without disturbing the scene | 8/8 | 8/8 |
| Text Undo and Redo stayed in the name field | 8/8 | 8/8 |
| Fresh inventory keypress could move the object | 4/8 | 8/8 |
| Ignore a repeat from the name and allow a fresh movement | 0/8 | 8/8 |
| Pass that sequence plus Undo, Redo and reload | 0/8 | 8/8 |
| Hold from the scene into the name and back, history and reload | 0/8 | 8/8 |

The four controls with inventory movement acted on a repeat carried over from the field. The remaining four did not support this route. All input tests used trusted browser events in the archived original HTML. Coordinate precision follows each on-screen inventory.

Run focus.py 218 and focus.py 227, then report.py and compare.py. With the local hub running, verify.py checked 896 recorded rows, both widths and replay keyboard navigation. ballot_test.py checked submission, recovery and retry on a disposable server. These web checks do not substitute for native device testing.
