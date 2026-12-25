# Exploratory probes after unmasking

These follow-ups were chosen after both arms hit the ceiling. They reuse the 96 original scripts and follow the same browser setup. Each probe has 12 builds per arm across the two models, two reference excerpts and three generations. Some outcomes depend on the previous action. Keep these descriptive results separate from the locked study.

| Additional probe | Alone | With skill |
|---|---:|---:|
| Held Space starts once | 12/12 | 12/12 |
| End of clip resets play label | 12/12 | 12/12 |
| Undo after adding another expense | 12/12 | 12/12 |
| Both changes retained after reload | 12/12 | 12/12 |
| Change password reflags confirmation before submit | 12/12 | 10/12 |
| Reject whitespace username with matching new passwords | 12/12 | 12/12 |
| Move formerly first item up after dragging it down | 12/12 | 12/12 |
| Repeat Enter on same item without refocusing | 12/12 | 12/12 |

The design-only arm passed 96/96 exploratory checks. The frozen arm passed 94/96. Both misses came from GPT-6.2 Astra, once per design reference. After a valid submission, changing the first password left a previously valid confirmation unmarked until the next submit. The code only rechecked confirmation on input if an earlier error was already recorded. This is a timing preference for this probe. It does not establish acceptance of an invalid form.

Each missed build and its paired baseline were replayed twice more with the same result. A third apparent miss was a false negative. The first exploratory matcher excluded the valid label “Replay video.” All 24 player builds were rerun with Replay allowed. The original records are in stress and confirm.json, with the revised player results in corrected. Run stress.py, explore.py, confirm.py, correction.py and adjusted.py in order in a scratch copy to reconstruct the data table. The planned study and frozen skill are unchanged. These few outcomes cannot establish a causal regression.
