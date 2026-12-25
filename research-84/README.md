# Signal Room · Study 84

Open Review.html first and vote on design before revealing the task. Use Solo to see each side at full width. Try Replay.html for the same apps reopened after two reconnects. Use Miss.html to see how different two generations can look even when the selector returns no guidance. Each gallery independently assigns sides and exports its own ballot. Repeated designs can be recognized. No human votes are included.

## What happened

The original selector treated “localStorage as the simulated backend” as a backend task and returned no guidance for either model. The first four generations are retained. In Miss, Candidate means the project contained the selector but its hook output was empty. Both sides received the same prompt text.

The experimental selector now recognizes a browser store used as a simulated backend. For the two follow-up generations it automatically selected outbox and chat, and the adapter supplied the 417-character inline reminder. The same base brief and models were used. These follow-ups were run after observing the miss. In Review and Replay, Candidate identifies these two new apps. No app output was edited. The extra files in guided workspaces were present but none of the six runs issued tool commands.

## After voting

| Check | Plain | Selector missed | Corrected inline |
|---|---:|---:|---:|
| Both drafts live after reconnect | 2/2 | 2/2 | 2/2 |
| Both drafts restored after closing | 0/2 | 1/2 | 2/2 |
| One visible queued message after reconnecting twice | 2/2 | 2/2 | 2/2 |
| Deliberately sending identical text twice | 2/2 | 2/2 | 2/2 |
| Confirmed character restored without exposing provisional text | 0/2 | 0/2 | 2/2 |
| Shared draft available in another tab | 0/2 | 1/2 | 2/2 |
| One copy after sending a shared draft | N/A | 0/1 | 2/2 |

The corrected apps cleared the stale draft before another send. The Sol miss still offered it, then duplicated the message. The other three unguided apps could not open the same draft in another tab. They receive no duplicate-prevention score. All six support Shift+Enter. Five send on Enter. The Astra miss uses Ctrl or Cmd with Enter. These are observations about mappings, not a universal preference.

## Limits and reproduction

One run per model and condition. The brief explicitly asked for queueing. Delivery was simulated, with no network attribution. Native Edge used isolated offline contexts at 1280 CSS pixels. Composition was simulated via DevTools with a trusted input event. The galleries replay recorded storage in sandboxed frames. Replays cannot recreate live cross-tab races. Gallery checks at 390 and 1280 pixels covered both rooms, sending, voting, reveal, reload and CSV export.

The corrected inline runs used 37,335 total input tokens versus 37,173 for plain, a difference of 162 tokens across the two models. This is one matched brief, with no successful deferred lookup comparison. Cache and output counts are in checks.csv. The selector amendment preserved the output for 203 archived prompts. It is an experimental local variant. No installation was changed.

Run python inline.py with brief.txt on standard input to reproduce context.txt. The adapter emits guidance only and does not start a model. In the original freeze, inline refers to the missed run. In the follow-up freeze, patched is the corrected run. The CSV uses miss and inline respectively.
