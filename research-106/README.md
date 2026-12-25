# Cuehouse · Restoring older notes

[Plain vs experiment](http://127.0.0.1:48731/106/Review) · [2.17.10 vs experiment](http://127.0.0.1:48731/106/Revision)

Vote on appearance first. In Reopen after restore, look in Moon Hotel for the draft Opal 942. Open versions and find the newer text beginning with Saffron 681. For live undo and redo, use Fresh start and edit a note before restoring. Submit on the local site. Standalone copies preserve browser ballots separately.

## Findings

Both experimental apps retained the exact text of the previous and restored notes in the visible version previews after closing all tabs and opening a clean context with just local storage. Both restored as a single undoable and redoable edit without disturbing the unsent chat draft. Both earlier plain apps kept previous text in history but failed the one-step undo test. Earlier 2.17.10 Astra had previews only. Its notes still showed the edit, so the corresponding replay is a preview-only case. Earlier Sol restored and undid the change but lost the previous text in history after reopening.

All 12 held and immediate Send trials passed. Both models passed the six concurrent editing cases, offline, composition, reload and focused history tests. The two galleries passed 64 checks across desktop and narrow layouts including history previews. Temporary ballot tests passed. The results.csv file uses blanks for unavailable or unmeasured outcomes.

## Scope

One synthetic prompt and one automatic inline generation each for Astra and Sol. Historical controls. No quality retries or generated app edits. Astra attempted two unsuccessful tool calls. The hint was already included by the adapter. No other design skill or human ratings. History previews for older apps were checked by prefix. The two experimental previews were compared in full. The previous builds were measured in study 105.

This 1,606-character experiment passed 334 routing checks, 13 isolated installation briefs and four exclusions. It failed four of 94 previous package tests, two exact hint expectations and two 1,450-character limits. It is retained as evidence only. Scripts depend on sibling studies. No live installation.
