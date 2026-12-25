# UX Instinct 2.5 · Design first

[Try the four interactive pairs](Compare.html) · [Compare the 3D screenshots](viewers.jpg) · [Download](UX-Instinct-v2.5.zip) · [Install](release/INSTALL.md)

Build the visual draft and main flow with the host design skill. Then load the relevant interaction checks and patch the existing UI. For an existing product, use its current screen as the starting point. The project hook selects topics automatically and supplies a local command. The portable skill uses the same checks. The installer leaves other design skills in place.

## What changed in the pilot

The same two models each built Nightshift FM and Flux once from synthetic briefs, without a separate visual design skill. The comparison shows each draft beside its own revised version. The assignment of left and right is hidden until reveal. Expand a panel, try the same action on both sides and vote. Each panel uses temporary storage. Restart resets both apps.

- In Nightshift FM, leave a draft in one conversation, switch and return. Try Shift+Enter and Enter.
- In Flux, focus the canvas and press F. Then type f in the notes field.

| Browser check | Draft | Revised |
| --- | --- | --- |
| Enter with simulated IME key code 229 keeps the chat draft | 0/2 | 2/2 |
| Room drafts, multiline entry and normal send | 2/2 | 2/2 |
| F enters native fullscreen on the focused canvas | 0/2 | 2/2 |
| Typing f in notes leaves fullscreen alone | 2/2 | 2/2 |

At 1280 × 800 and 390 × 844, both chat screenshots matched byte for byte. All four viewer comparisons kept the canvas position and dimensions. Viewer controls changed. The light viewer gained pan and fullscreen, the dark viewer gained fullscreen. On the narrow dark viewer the hint wraps. No horizontal document overflow or uncaught browser errors were recorded in the final checks. The screenshot sheet shows the draft on the left within each pair.

## Limits and reproducibility

The initial workspace trial was blocked by automatic approval review. The hosted test used read-only calls and the local harness retrieved checks after the draft. Native hook timing and voluntary compliance remain unverified. Tests exercise the installed hook command and local retrieval. These are development examples with one run per app per model. No human preference result is implied.

An exploratory full-file rewrite added unrequested chat features and broke one viewer. The original Astra viewer also contained an invalid exponent expression. The final pilot corrected that one expression in the common input before both sides, narrowed chat guidance, and asked for exact replacement pairs. Every edit matched once and applied without manual changes. The output format and guidance both changed, so their contributions cannot be separated. The skill itself recommends targeted edits and does not enforce a particular patch format.

[Browser measurements](audit.json) · [Interaction checks](interactions.json) · [Raw drafts and edits](patched/) · [Release hashes](manifest.json)

Run `python package_release.py` to verify the previous release lock, package this version and exercise the extracted tests. With Edge and Playwright installed, run `python review.py`, `python compare.py` and `python interact.py` here to repeat local checks. The pilot generation scripts call hosted Codex separately. They are excluded from the installer.

