# Recovery and concurrent writes

Open [Index.html](Index.html) and vote before reading the results. The two new Proof pages compare the same original Sol control to fresh revisions of its draft. These are regression checks on a known example. They should not be counted as independent apps or votes. The review pages simulate temporary per-frame storage and a queue for exclusive access. The overlapping-write tests run separately with actual browser storage and locks on a locally intercepted test origin.

## What the stress test changed

The test opened two different notes, edited each and reopened both in a new page. In the overlapping case it triggered the companion edit immediately before the first storage write. This makes a particular timing reproducible. It does not estimate how often users experience it. The browser ran at 390 and 1280 pixels wide.

- [2.10](saves/interleave.json) kept both separate notes in the sequential case but lost one during the forced overlap. The same timing also exposed a remaining race in 2.10.2 chat. The earlier chat fix covers sequential stale tabs. A new chat generation with locks has yet to be verified.
- [2.10.3](writes/proof-overlap.json) kept both notes but performed 272–362 writes during a 400 ms idle sample. Each remote change provoked a save. That generated editor is excluded here.
- [2.10.4](idle/proof-overlap.json) kept both notes open in the correct tabs, reopened both, and made zero writes during the same idle sample in all four cases. [Rapid input](idle/burst.json) and [mid-sentence typing](idle/caret.json) passed. In [separate sequential checks](idle/collision.json), four same-note cases retained only the latest text in the list after the other tab refreshed. That test alone cannot establish a conflict. In the two same-note tests with pending unsaved work, both edits survived.
- After [snapshot recovery in 2.10.4](idle/reopen.json), both texts survived, but the two visible list labels were identical. Choosing the first row after returning opened the original. This motivated a check for visible identity even when timestamps match.

