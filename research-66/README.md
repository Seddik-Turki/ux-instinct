# Relay · Study 66

Start with Start.html. Each gallery randomizes its own sides. There are eight generated builds. The remaining views reuse builds with different saved states. No user preference votes were collected.

## What changed

A single message visible after a stale send can be misleading. In one plain version, a second send replaced the whole history. A message in a different channel vanished. In two guided Sol builds, the second message survived but the first appeared twice.

The revised chat paragraph gives the same unchanged draft revision one send ID across tabs and recovery. Only an edit makes a new revision. The commit checks the room and revision together. Test a deliberate repeat separately.

| Check | Plain | Original compact | Folio revision | Relay revision |
|---|---:|---:|---:|---:|
| Enter, Shift+Enter and synthetic IME | 2/2 | 2/2 | 2/2 | 2/2 |
| Retype identical text and deliberately send twice | 2/2 | 2/2 | 2/2 | 2/2 |
| Queue offline, reconnect and retain the other channel draft | 1/2 | 2/2 | 2/2 | 2/2 |
| Second tab opens the saved draft | 1/2 | 2/2 | 2/2 | 2/2 |
| One visible message after two scheduled form submissions | 1/1 | 1/2 | 1/2 | 2/2 |
| One copy in Props and the later Sound message survives | 0/1 | 1/2 | 1/2 | 2/2 |

A plain build disabled sending offline and did not restore the draft in another tab. Tests requiring a shared draft exclude that build. Both revised apps refreshed the older composer after a new edit elsewhere. We observed the newer draft and skipped sending the changed text. There is no evidence here that both versions of an edit can be sent safely. Delivery is simulated. Counts reflect the rendered history after reopening and do not verify network delivery.

## Reading the comparisons

- Review compares plain with the Folio guide. Compare uses the original compact guide and the Folio guide. In each, Candidate identifies Folio.
- Replay uses the same conditions as Review. Two pairs replay an offline attempt. Only one plain application supported a shared draft, so only one pair replays the cross-channel interruption.
- Retry compares Folio with the Relay guide after the same cross-channel interruption. Candidate identifies Relay. The simulated storage is isolated by frame. The actual multi-tab tests used separate native pages on one offline origin.
- In the CSV files, control means plain, prior means the original compact guide, guided means Folio and revised means Relay. Empty cells mean inapplicable or untested. Width checks use 390 and 1280 CSS pixels. Scheduled and cross-channel checks used 1280. Submissions used a shared timer deadline, without a guarantee of simultaneous execution.

## Scope

One run per condition per model, gpt-6.1-sol and gpt-6.2-astra. All received the same starter and request. The first six were frozen together. The Relay revision followed inspection of failures. Treat the improvement as exploratory. The input specified localStorage for the offline gallery. Queue testing used the form button because one app relabeled Send while disconnected.

Guided setups combined the portable 2.15.0 skill with project instructions. Sol attempted skill reads but the commands failed. Astra had no observed call. Automatic selection and visual preference remain open. To test the optional candidate in an isolated project, replace the compact guidance section of AGENTS.md with candidate.md. Existing installations are unchanged.
