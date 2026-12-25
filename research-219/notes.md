## Reading the results

[Build results](results.csv) · [Token usage](usage.csv) · [Local offline experiment](../research-223/README.md)

Each denominator counts four builds, two from Astra 6.3 and two from Sol 6.2. Repeating interactions checks reliability within each build. Small samples and a single synthetic brief limit generalization. No visual preference score is inferred.

Automatic activation supplied the 1,450-character guidance from the local route inline for all four assisted builds. This measures delivery through a hook. It does not measure spontaneous discovery. Median uncached input was 7,524.5 tokens without and 10,968.5 with guidance. Median output was 17,002.5 and 20,561.5 tokens respectively. Assisted builds logged five failed commands in total, controls zero. Tool use and cache hits vary.

The primary offline test favored controls. One assisted build still showed the queued message in the composer while awaiting delivery, even after 150 ms. No setTimeout callback was held during either supplemental probe in this round. A separate local experiment tests clearing after successful enqueue. Its results are excluded here.

The strongest gains involved returning to a project, keeping histories separate and recovering unsent work after closing two tabs. Three controls used modal editors which prevented simultaneous editing and blocked the unfinished switch. Those three count as unavailable in the all-build totals. Of the builds supporting concurrent editing, 0/1 controls and 4/4 assisted passed mixed Undo. A modal can be a legitimate design choice.

## Verification

Tests run in isolated Edge contexts against original generated pages. The first assisted Astra navigation exceeded the initial harness timeout. The initial records remain locally with .initial suffixes. Only the initial navigation allowance changed from 3.5 to 16 seconds. Original applications were retained.

The review uses simulated per-panel storage and bridges nested editors. Native focus, history and reopening can differ. Use the recordings for original behavior. The width sweep found excess document width in one control at 320 and 336 pixels. DOM warnings cannot rule out visual collisions in every state.

All 2,688 replay steps and 32 live keyboard comparisons at 390 and 1280 pixels matched the original observations. Submission, updates, persistence and retry passed on a disposable server.
