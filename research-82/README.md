# Quire · Study 82

Open Review.html offline first. Vote on the visual design before expanding the task. Use Solo to judge at full width. Export the ballot before revealing. Interrupted.html replays the same four builds from each app’s own saved data. The sides are randomized separately, so a letter can refer to a different app across pages. Try both before revealing to reduce recognition bias.

## How to read the replay

The writer inserted “Note: ” and then started entering 港. While the spelling みなと was still provisional, the browser captured localStorage. No Japanese keyboard is needed. The expected result is the confirmed prefix with the original opening sentence. The interrupted replay checks what would return after losing the live page, not a normal close that may trigger a last save.

## Results after voting

| Check | Plain | 2.16.5 adapter |
|---|---:|---:|
| Confirmed prefix recovered at interruption without provisional text | 0/2 | 2/2 |
| Stored no provisional spelling during conversion | 0/2 | 2/2 |
| One Undo removed only the confirmed word, Redo restored it | 2/2 | 2/2 |
| Kept confirmed draft on reload | 2/2 | 2/2 |
| Kept both manuscripts separate and retained saved text in storage | 2/2 | 2/2 |

The first two rows describe the same underlying failure. All four apps retained the baseline prefix and confirmed character in the corresponding control snapshots. The saved-version check looks for a unique marker in browser storage after overwriting the live draft and reopening. It does not grade the history browser. No human votes or design preference are included.

## Scope

One independent generation per condition per model. No starter or styling brief. The textarea and localStorage were specified for reproducible testing. The prompt names autosave and saved versions. It does not mention IME, interruption, history shortcuts or draft isolation. The same prompt hash identifies each base request. Generated apps are unedited. The galleries sandbox them with isolated browser storage. Native tests used an offline origin in Edge at 1280 CSS pixels and browser-generated composition events. Replay checks at 390 and 1280 cover the stored body, typing, reopening, voting, reveal, export and page reload.

A first restoration method injected snapshots into an already running app. A pagehide save could overwrite them on reload. The reported results instead use a new browser context per snapshot, injecting and verifying the exact saved entries before app scripts run. No app was regenerated.

## Activation and resource use

Both guided runs received the same automatically selected 524-character prompt through an adapter. Both attempted the local checks command and it failed. The short reminder was available, with no evidence of a successful full lookup. This does not verify native hooks or establish causality. The frozen skill SHA-256 and file hashes are in freeze.json.

| Model | Arm | Input tokens | Cached input included | Output tokens |
|---|---|---:|---:|---:|
| Astra | Plain | 19,107 | 18,304 | 3,123 |
| Astra | Guided | 57,980 | 50,181 | 3,554 |
| Sol | Plain | 18,096 | 10,496 | 4,400 |
| Sol | Guided | 55,025 | 42,827 | 5,948 |

CLI totals include tool exchanges and cached context. Each guided run attempted two commands. Total tokens are not the length of the skill or an invoice. The additional input makes inline guidance without a tool round trip worth testing.
