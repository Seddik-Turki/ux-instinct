# Towpath · Send after a tab switch

[Plain vs 2.18.31](http://127.0.0.1:48731/504/Review) · [2.18.30 vs 2.18.31](http://127.0.0.1:48731/504/Revision) · [Local preview package](../research-506/UX-Instinct-v2.18.31-preview.zip)

Judge design first. Full screen preserves the running app. New tab opens an independent session. Submit saves choices locally. The galleries reuse some apps.

## Results

Two independent generations per condition on each of Astra 6.3 and Sol 6.2. Both assisted conditions received automatically attached hook output. The product required shared drafts. No interaction instructions in the brief, design skill or optional checks. Only the tab-switch instruction differed between assisted prompts. There was no reroll. No visual preference was scored automatically.

| Builds passing out of four | Plain | 2.18.30 | 2.18.31 |
|---|---:|---:|---:|
| Unchanged draft sent once after return | 4 | 1 | 4 |
| Replacement held for fresh click | 0 | 4 | 4 |
| Original words retyped, still held for fresh click | 0 | 4 | 4 |
| All three paths twice with trusted clicks | 0 | 1 | 4 |
| Release outside leaves unsent draft then fresh send works | 4 | 4 | 4 |
| Ordinary click, Enter and Space | 4 | 4 | 4 |
| New draft restored after single insertion, Undo twice, Redo and reopen | 0 | 4 | 4 |
| Undo and Redo confined to new draft with individual keystrokes | 4 | 4 | 4 |
| Whole draft in one Redo after individual keys | 0 | 1 | 1 |
| Median output tokens | 16,993 | 18,608 | 16,681.5 |
| Inline guidance characters | 0 | 980 | 1,094 |

All 12 outside releases were safe. The original 72 interrupted trials and 12 outside releases are separate. A deliberate policy of cancelling on focus loss may be valid. This test requires one send after a matching click returns. The small sample supports trying the candidate. It cannot establish reliability on other products.

## Checks

The strict width test flagged one revised build at 390 and 680 px. The message row uses a negative six-pixel margin. clipping.py confirmed the full text remained inside the visible scrolling feed at both widths. Opening layouts had no measured text overlaps. One draft screenshot had a black band. recapture.py archived that trial under capture-pilot and repeated the same browser path on the same build. All measured outcomes matched. The new capture passed inspection.

See protocol.md, freeze.json and inspect_builds.py for the frozen generation plan. summary.py, evidence.py, outside.py, history_audit.py and analyze.py produce scores.csv, results.csv, outside.csv, history.csv and recovery.csv. Whole-draft recovery is stricter than edit grouping. Replay tests includes 90 states per app. steps.py and steps.py Revision exercise browser interactions. ballot_test.py uses a disposable database. verify.py checks the galleries against source and captures.

The guide on the review hub is independent of the benchmark. guide_test.py checks its six links, keyboard access and search.

