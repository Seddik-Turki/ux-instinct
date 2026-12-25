# Bayline · Changing the selection with Right held

[Blind comparison](http://127.0.0.1:48731/141/Review). Choose Hold through selection. Compare the bench X immediately before and after releasing the key. The arrows also work inside the live apps.

New interactions on eight original study 117 builds, two runs per model and arm. The skill was 2.17.18. This experiment tests existing behaviors and does not measure a newer release.

| Check | Without | Assisted |
|---|---:|---:|
| Hold · No movement on selection or repeat | 0/4 | 4/4 |
| Hold · Fresh Right moves bench only | 4/4 | 4/4 |
| Hold · Two separate edits with Undo and Redo | 0/4 | 4/4 |
| Release · No movement on selection or repeat | 4/4 | 4/4 |
| Release · Fresh Right moves bench only | 4/4 | 4/4 |
| Release · Two separate edits with Undo and Redo | 0/4 | 4/4 |

The browser received three Right keydowns on the kiln. After a mouse click selected the workbench, two additional repeated keydowns came before keyup. The comparison case released before clicking. Both cases then used one fresh Right tap, two Undos and two Redos. All three objects' displayed coordinates were checked. The comparison table in the app shows the two X coordinates. This benchmark favors preventing accidental motion after a change of selection. Continuing to move the newly selected object could be a deliberate choice in another tool.

All four unassisted apps moved the bench by 0.10 to 0.20 m on the continued key. All four assisted apps waited for the next press. All eight moved only the bench on a fresh press. The unassisted apps also lacked the full history behavior in the release-first case.

Verified all 288 replay rows. There were two separate live checks at two widths. Each moved the kiln in 15 of 16 panels. The first missed a desktop assisted panel in Sol run two. The second missed a desktop control panel in Sol run one. The misses did not reproduce consistently. The controlled standalone trials had valid key events and initial movement in all 16 cases. Scripts depend on adjacent studies. No real votes included.
