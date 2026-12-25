# Margin · Study 71

Open Review.html and vote before revealing. Type a few words before the first paragraph, accept the edit, then try Ctrl+Z and Ctrl+Shift+Z. Repeat with Reject. Save a version, type a different sentence, use Reopen and inspect the version through History. The embedded editors use simulated storage. The measured tests used real browser storage in isolated offline Edge contexts.

| Check | Plain | With selector context |
|---|---|---|
| Apply only the intended replacement after earlier typing | Pass | Pass |
| Undo and redo Accept with text and pending state together | Fail | Pass |
| Undo and redo Reject with the earlier typing intact | Fail | Pass |
| Reopen a saved snapshot and preview without changing the current text | Pass | Pass |
| Recover typing after the last explicit save | Pass | Fail |

Both widths, 390 and 1280 pixels, agreed. The first history probe missed collapsed details. The corrected probe opened each saved version and inspected its actual text. The unsaved draft check measures an implicit convenience beyond the explicit save action.

One pair from gpt-6.2-astra, routed first. The 2.16.1 hook selected reviewedits, versions and editor. A local adapter appended context.txt to the common input. The model attempted to run the suggested command and it failed. The short fallback mentioned undo and preserved typing. This experiment cannot establish successful tool invocation, preference or causation. No project instructions or portable skill were present. No second model was run because weekly headroom was limited.

Preflight originally used “edit the article”, “a proposed change” and “Read-only project”. The selector returned no guidance. Both generated versions used the same rephrased brief with “work on the story”, “proposed changes” and “Return code inline only”. The unchanged selector therefore faced a favorable case. Do not count this as independent evidence of routing coverage.
