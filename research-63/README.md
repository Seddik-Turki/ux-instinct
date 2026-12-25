# Loom • Round 63

[Open comparisons](Start.html) · [Saved-state replay](Overlap.html) · [Outcomes](results.csv) · [Reverse-order results](reverse.csv)

## Skill visibility

The local Codex registry recognized the unmodified 2.15.0 preview as an enabled repository skill. The ordinary test environment listed 201 skills. Clean temporary profiles found one additional skill after project installation. A direct metadata question got an ABSENT answer from both models. A separate name-visibility probe with Sol distinguished the installed name from missing controls but showed no description, even for two synthetic test names at opposite ends of the alphabet. The client did not demonstrate why it omitted descriptions. Do not infer that all clients truncate them at a particular count.

On an ordinary task, neither portable-only run attempted a skill command. Both project-guide runs attempted to read the skill and execute checks. Both chose chat and outbox. Sol also chose reentry. All observed shell commands in the hosted test failed, including a separate trivial one-file read. The same checks render locally. A command attempt proves topic selection only. The guide was already available through project instructions.

## Results from ten outputs

Each setup used the same messenger file and identical prompt, with one run per model. Sol and Astra ran the initial three setups in opposite orders. The two shorter project instructions were separate follow-ups informed by missed behaviors. The last one added a paragraph on storage conflicts. These are exploratory comparisons on one starter application. They do not predict a general win rate.

| Setup | Both drafts on reload | Enter sends | Queued note and draft across two tabs |
|---|---:|---:|---:|
| Plain | 1/2 | 0/2 | 0/2 |
| Portable | 1/2 | 0/2 | 0/2 |
| Portable and project topic map | 2/2 | 0/2 | 0/2 |
| Portable and short behavior guide | 2/2 | 2/2 | 0/2 |
| Portable and short guide with shared storage | 2/2 | 2/2 | 2/2 |

The first two columns require a pass at 390 and 1280 pixels in offline Edge. The last is a separate two-tab desktop case. One tab queued a note offline while a previously open tab edited another room. Both closed and the app reopened. Reversing the sender, room and close order at 390 and 1280 pixels gave the same split. Only the two shared-storage variants kept both items. All ten outputs kept the queued note visible exactly once in its original room during a simpler single-tab reconnect test. That check alone missed the cross-tab problem. No actual backend or delivery receipts were tested. The composition probes dispatch synthetic key events. They do not replace a real input method or physical device.

## Review

The first four comparisons reuse each model's plain output. The next two compare the project map with the shorter guide. The two final cases compare the shorter guides before and after the storage addition. The saved-state replay starts with native browser records captured after the two-tab exercise. The sandbox uses an in-memory adapter for the small subset of IndexedDB calls in these outputs. It does not implement concurrency, real delivery, background tabs or cross-tab synchronization. Use the replay to inspect saved state. The independent native measurements used the browser's own storage implementation.

## Audit

A Windows filename collision between the initial draft and the generated review temporarily changed four prompts. Those four outputs were excluded. The restored draft matched the frozen hash and only affected prompts were regenerated. The final ten prompts all hash to d1a70eaa58e05c8e9fc1936ef53ed0683dff6b6c58699dc20ea010a91ade1ed0 after newline normalization. All displayed outputs were checked against generation records. No classification marker was added to the app prompt. The short project guide is an experimental standalone option, with no automatic edits to any existing project. It has not been tested across all the domains it mentions.
