# Bayline · Selection and view changes

[Blind comparison](http://127.0.0.1:48731/178/Review) · [Earlier vs later](http://127.0.0.1:48731/178/Revision)

Hold Right on the kiln for five keydowns. Release, select the workbench and tap Right. Undo twice then redo twice. Repeat with a change to the top view between objects. All three positions must agree at each step, including the untouched shelving.

| Sequence | Without | 2.17.16 | 2.17.18 |
|---|---:|---:|---:|
| same · repeat | 4/4 | 4/4 | 4/4 |
| same · moved | 4/4 | 4/4 | 4/4 |
| same · undo | 0/4 | 0/4 | 4/4 |
| same · redo | 0/4 | 4/4 | 4/4 |
| same · pass | 0/4 | 0/4 | 4/4 |
| switch · repeat | 4/4 | 4/4 | 4/4 |
| switch · moved | 4/4 | 4/4 | 4/4 |
| switch · undo | 0/4 | 0/4 | 4/4 |
| switch · redo | 0/4 | 4/4 | 4/4 |
| switch · pass | 0/4 | 0/4 | 4/4 |

The two paths give the same full-cycle results. This supports keeping the held-key guidance. It does not demonstrate an independent gain from changing view. The redo column measures the final two positions in the sequence and can pass even if Undo only reverses part of the held movement.

These are new measurements on 12 earlier study 117 apps, one 3D brief in Edge. The test reuses study 177 with different object labels and the older coordinate reader. Camera activation uses a visible view control plus a changed canvas screenshot. It does not check a camera matrix. Two live galleries passed disposable vote tests and 512 replay row checks. The live panel smoke tests cover movement at 390 and 1280 pixels in Solo. The exact history tests run against standalone originals.
