# Kiln · linked tabs

[Four blind pairs](http://127.0.0.1:48731/316/Review) · [Native results](results.csv) · [Focused description repair](http://127.0.0.1:48731/317/Review)

Type Lime 618 in Juniper chat. Click Link tab on the same side. Send from that window if the draft appears there. Return to the original composer and try Undo then Redo. For descriptions, prepend Lime 618. Open a linked tab, return to the first description and click inside it. Switch back, change the prefix to Rose 972 and save. Return to the first editor, undo and redo. The refocus step matters. Opening a tab by clicking a button can blur the first editor.

These are the same eight study 303 apps, with additional scenarios. Full screen keeps the current live state. The arrow opens an independent copy. Link tab opens another sandboxed preview and relays simulated storage events on that side only. Reset and pair changes close linked previews. Use the main review to vote. Reloading the linked about:blank window is outside the simulation. Links use asynchronous updates and do not emulate storage quotas or simultaneous writes exactly.

| End-to-end trials | Shared starting edit | Stable through undo/redo and fresh open |
|---|---:|---:|
| Control chat | 2/4 | 0/4 |
| Assisted chat | 4/4 | 4/4 |
| Control description | 0/4 | 0/4 |
| Assisted description | 4/4 | 3/4 |

No starting edit in the second tab means the later steps were skipped. Those builds do not pass end to end. The editor task tests a change before explicit Save. Some apps intentionally require Save before sharing text. One assisted description reverted to the earlier branch. The newer text was still available as a choice in the separate recovery check. Background focus behavior may differ in visible browsers.

stale.py uses original files, native storage and separate tabs in Edge. compare.py builds the linked practice gallery. verify.py and note.py check the live page against initial sharing, return, undo and redo. audit.py verifies all 32 field-by-width replays and source hashes. The separate original-file trial includes the fresh open. Sandbox, fullscreen, standalone tabs and vote retry were tested without submitting real votes.
