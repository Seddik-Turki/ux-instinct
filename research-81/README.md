# UX Instinct 2.16.5 preview

Open Start.html offline to compare advice for the same brief. Switch between checks and hook prompts. Reveal after voting and export your ballot. Briefs 17–28 are held out. Review.html and Revision.html replay the original Margin editors and a manual fix from study 80. Read Margin-notes.md after voting. The two replays may share ballots with earlier copies in the same browser. No votes are bundled.

## Change

Keep provisional IME text out of saved drafts and undo history. Commit a changed conversion once. Preserve redo on cancellation. The full editor rule now uses 239 characters instead of 261. The short reminder also addresses interrupted text entry. Review-only checks add a reminder when space permits. The project guide and field reference include the conversion test. Writing apps with autosave can now trigger editor advice.

## Measurements

The topic checks in results.csv passed for both versions on all 28 cases. Topic presence alone misses two failures. The cue and rule columns indicate whether the new IME advice actually appears in the short prompt and full checks.

| Cases | New guidance shown |
|---|---|
| Development writing tasks 1–9 | 9/9 |
| Development exclusions 10–16 | 0/7 |
| Held-out writing tasks 17–22 | 4/6 |
| Held-out exclusions 23–28 | 0/6 |

A chapter editor and a tool for composing short stories received generic editing guidance only. The candidate stayed within 566 characters for the prompt and 1,409 for full checks on these cases. Both package copies agreed. A chat test that previously excluded any IME advice in text editors now rejects chat-specific guidance and requires native text undo instead.

The release passed 79 unit tests, 334 historical cases, 13 disposable integration briefs and four integration exclusions. The same 171 of 175 prior cross-domain cases passed in both versions. Four earlier misses remain. No new app generation, native hook activation or design preference was measured. No global installation was changed.

Archive SHA-256 is ab1f0c3e176894b14d1798fe42420acdccdbd6e49065ea133cc7ebbe846e4779.
