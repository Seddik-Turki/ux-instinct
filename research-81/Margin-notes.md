# Margin · Study 80

Open Review.html to compare the archived plain and guided editors. Open Revision.html for the guided editor alongside the same UI with a manual change. Both galleries reuse captured data and the same guided app. Hold off revealing the sides until after voting on design and behavior. The second trial reuses the designs. No votes have been collected.

## Try it without an IME

In Interrupted conversion the author had added “Note: ”, then started composing 港 (harbor) but had not confirmed the reading みなと. Inspect the beginning of the reopened article. The earlier note should remain and the provisional spelling should be absent.

In After confirmation the author confirmed 港. Focus the text and press Ctrl+Z once, then Ctrl+Shift+Z. The manual comparison isolates how saved edit history behaves. Native browser undo may be empty after reopening. The plain app's original live Ctrl+Z result is recorded in the CSV and cannot be inferred from its replay.

## Results

| App | Draft restored at interruption | One Undo after confirmation, live | Redo prior review after cancel |
|---|---|---|---|
| Plain | Included unfinished text | Passed | Excluded |
| Earlier guided | Lost Note | Restored provisional spelling | Failed |
| Newer guided | Included unfinished text | Restored provisional spelling | Failed |
| Manual change | Last confirmed text | Passed | Passed |

Plain could not undo the earlier review decision, so it never reached the cancellation test. The older guided version did not store the draft. All four apps correctly displayed the final confirmed word before Undo. The manual change defers recording during composition, records the confirmed change once and leaves history alone when the text is unchanged. It also leaves keyboard history shortcuts alone during conversion. No new models were run.

## Limits and files

The original outputs came from studies 71 and 73, one gpt-6.2-astra response per condition. These predate the 2.16.4 preview. The measured behavior cannot establish whether the skill caused a failure. Edge generated trusted input via the DevTools protocol on a 1280-pixel viewport. Restoring captured localStorage approximates reopening from a snapshot. It is not a browser crash or a physical input method test. The replay galleries were checked offline at 390 and 1280 pixels with votes, reload, CSV export, restored editor state and guided undo/redo.

In results.csv, storedPreview indicates provisional characters in localStorage before confirmation. staleHistory indicates provisional characters anywhere in saved data after confirmation or cancellation. atomic means one undo restored the exact prior text and review state. Blank cells are untested. Scripts depend on earlier local archives. The two HTML comparisons work standalone. candidate.md is proposed editor guidance.
