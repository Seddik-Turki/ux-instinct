# UX Instinct 2.11.1 · Round 31

Open Review.html locally. Rate design before opening the tasks. A/B order is assigned per trial and saved with votes if the browser allows local file storage. Exported CSV reveals the key. Use fictional text. Changing trials restarts the embedded apps. The sandbox uses per-frame memory and simulated locks. Persistence and native fullscreen tests run separately in Edge.

## Findings after voting

These are two targeted replays with one Sol revision per condition. Folio reuses the Astra draft from Round 30 against 2.11. Axis reuses the Sol draft from Round 29 against 2.10.6. The automatic selector supplied 1,418 and 1,433 characters respectively. The harness selects topics automatically. It cannot establish end-to-end skill discovery in an editor. This is exploratory evidence from known tasks.

### Folio

Accept and Reject now return focus to text. Immediate keyboard undo and redo worked at both widths. A visible touch Undo worked for both choices. Touch Redo lacked a visible button. In 2.11, focus dropped to the page and immediate keyboard and button undo were unavailable.

The duplicate phrase test was inconsistent across widths, so save_boundary.py tested both sides of an autosave. When the edit was still unsaved, both versions passed. After autosave, 2.11.1 failed at both widths. On reload the text was correct but the accepted proposal remained open. The saved model replaces document objects while an existing button still holds a previous proposal reference. The handler filters by object identity. This explains how text can change without removing the proposal. 2.11 passed both timings. Keep this as a regression candidate. Do not promote 2.11.1 as a general upgrade.

### Axis

The red battery in the exploded view occupied about 304, 336 and 411 square CSS pixels at phone width in the older guided, newer guided and prior control versions. Starting from the visible red centroid, 6, 7 and 7 of nine synthetic taps selected it. Each selected it for all nine desktop taps. No tap on a red sample missed. Outside-mask hits can include shaded edges. This small probe measures geometry and proximity, without establishing human accuracy. The initial hit.py sample used a scanline point. Use points.py for the centered follow-up. Geometry was unclipped at rest and full explosion in both measured views. Linked selection, drag cancellation, hide and reassembly passed. F did not enter fullscreen in this Sol viewer. The brief did not require fullscreen.

Pixel drift from the common draft was 1.058% and 4.753% on Axis, 0.064% and 0.032% on Folio at 390 and 1280 respectively. See drift.json for baseline data. RGB difference threshold is over 16 on any channel. Visual preference remains for voters.

## Reproduction

Keep the sibling research directories together. Unzip UX-Instinct-v2.11.1.zip into research-31/release so it directly contains package. Use Python 3.12 with Playwright, Edge and Pillow. Run python audit.py to verify prompts, python review.py to regenerate the ballot, then python verify.py. Run python -X utf8 with each of folio.py, history.py, folio_overlap.py, axis.py and size.py followed by skill. Run decisions.py, save_boundary.py, points.py, fullscreen.py and drift.py without arguments. Use a scratch copy to avoid replacing evidence. The earlier programs in research-29 support the geometry checks. Generated files are unchanged. No hosted calls are needed to reproduce browser tests. Running the separate pilot.py generator directly on a missing trial invokes hosted Codex.

The skill archive is a local development candidate. Its SHA-256 is 33e3f6c5e81838276fd9e5814d3932a5d1991c02aacbd554e763eaa36b084fa9.
