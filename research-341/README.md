# Pinwheel · Frozen rotation study

[Review four pairs](http://127.0.0.1:48731/341/Review) · [Raw measurements](audit.csv) · [Protocol](protocol.md) · [Geometry](protocol-geometry.md) · [Follow-up](../research-343/README.md)

A furniture designer rotates three independent panels around a common post, edits a design brief and chats with the fabricator. Each of the two model families generated two independent pairs. The same synthetic request was used in every run, without a design companion or quality retries. The runner invoked the frozen automatic 2.17.83 hook and passed through its exact text in assisted runs. It recognized chat and media but missed angular editing. The request specified code-only replies, so the hook's optional command was never run. This measures the inline response.

| Result | Alone | Initial hook |
|---|---:|---:|
| Viewer started | 3/4 | 4/4 |
| 384° sweep within five degrees of the pointer, neighbors fixed | 3/4 | 4/4 |
| Escape restored the pose after movement and release | 0/4 | 0/4 |
| Ctrl+Z followed by Ctrl+Shift+Z restored both poses | 1/4 | 0/4 |
| Brief and chat isolated through undo and redo | 0/4 | 0/4 |
| Unsent chat returned after closing and reopening | 0/4 | 4/4 |
| Send button delivered and cleared | 4/4 | 3/4 |
| Enter delivered and cleared | 4/4 | 4/4 |

One assisted UI duplicated an icon ID on a button. The button stayed disabled, even though Enter sent correctly. That app's message sequence used Enter after documenting the failed pointer path. One control required an explicit Save for the brief, so the unsaved interruption result does not represent an explicit save. A different control's shared shader uniform had mismatched precision. The unmodified gallery preserves its startup error. [Compare both repaired viewers](http://127.0.0.1:48731/345/Review).

See the follow-up for reproduction and limitations. On the 736 by 375 check, every functioning viewer provided an accessible blue pixel target after scrolling the canvas into view. This is a hit test, not a complete assessment of layout or usability. No design verdict inferred.
