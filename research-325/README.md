# Offprint · magazine production benchmark

[Four blind comparisons](http://127.0.0.1:48731/325/Review) · [Offline queue repair](http://127.0.0.1:48731/329/Review) · [Measurements](scores.csv) · [Repeated sends](repeats.csv)

Read the article before judging design. Try Full screen to keep the current editor or the arrow for a fresh separate tab. For the multi-tab task, type Lime 618 in the chat for Drift, wait for it to save, click Link tab, send there and return. Undo and Redo in the first composer. Try conflicting drafts starts with the state captured after an interrupted edit. Submit votes saves to the local inbox.

## Frozen generation

2.17.75, GPT-6.3 Astra and GPT-6.2 Sol. Two generations per model per arm. No design companion, no quality retries and one synthetic brief. study.py executes the actual packaged prompt hook locally and passes the resulting text to hosted Codex in the assisted arm. All four assisted runs received the same 1,028-character cue. The original words “revise the article” triggered general editing guidance and missed the specialized local history, conflict and remote send guidance. This limitation was kept in the original run. See protocol.md, freeze.json, brief.txt and revised.txt.

| Successful original apps | Without | With |
|---|---:|---:|
| Shared chat stayed clear through return, Undo, Redo and reopen | 0/4 | 4/4 |
| Article current across those same checkpoints | 0/4 | 2/4 |
| Article current after explicit initial Save where available | 0/4 | 2/4 |
| Both competing drafts selectable after reopening, either field | 0/4 | 0/4 |
| Offline queue and next draft through reconnect | 3/4 | 2/4 |
| Two identical deliberate sends and later draft after two reconnects | 3/4 | 2/4 |
| Another tab edits the article while the first has a new chat draft | 0/4 | 4/4 |

All counts include absent sharing. Three controls initially shared chat. Two rich-text controls added paragraph spacing when the whole document was filled. The supplemental prefix_check.py edits only the prefix. Both accepted that edit but still failed to update the original tab. The primary observations were preserved. One assisted app updated the article when it lost focus. The other missed the remote change even after blur. Both lost the newer article after returning and using Undo and Redo. The explicit blur trials are separate from the primary endpoint.

Both assisted Sol builds left the queued text in the composer. The original queue retained the newer draft when it was explicitly replaced, but composing directly after the first send could combine drafts. The manual adjustment in 329 is separate from this score.

All 80 field arrow selection probes passed. The editor documents differ, so layout flags are diagnostic. The 320px local page width in one control was 327px. No design vote was inferred. Median output tokens were 17,176.5 without and 17,870.5 with assistance. Median uncached inputs were 7,497 and 4,847, including tool activity and with varying cache hits. This is one brief, not a general cost estimate.

## Testing

Use Playwright with Edge and Pillow. Run measure.py per build, repeats.py, scores.py, repeat_report.py, fit_report.py, costs.py and audit.py. The generated files are immutable and checked by hash. compare.py builds the gallery. Use verify.py and note.py for linked views and labtest.py for conflict previews at 390 and 1280. Native runs use localStorage on an offline origin. Gallery storage is simulated. The two assisted Astra previews need a source-checked message adapter for their direct child editor calls. The adapter preserves sandbox isolation and routes input to the original event handlers. It can change event timing. The linked article tests for those apps explicitly blur the first editor to match browser-window switching and compare against blurred.py. They do not replace the primary results. IME traces use browser automation. Physical mobile and IME hardware remain untested.
