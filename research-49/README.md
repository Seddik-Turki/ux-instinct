# Liner replay · Round 49

Start with [Review.html](Review.html) and [Conflict.html](Conflict.html). Choose the design first, try the task on each side, then vote on interaction. Use fictional text only. The second gallery starts after both tabs have closed. Look for both versions of the edited line and use Reopen after viewing a copy. Choose a single side for the most room. Use the keyboard if a control is hard to reach.

The four general revisions are repeated from Round 43. Recognition can weaken blinding. Each page keeps a separate local ballot. Keep the exported filenames for the combined ballot reader. Results, CSV files and raw outputs reveal the assignments.

After voting, open [Results.html](Results.html), [findings.md](findings.md) and [protocol.md](protocol.md). The archive contains offline simulations. Native browser tests use separate contexts with the original generated HTML. The galleries isolate the scripts and simulate storage and locks per side. They replay saved states, without simulating simultaneous writers.

## Reproduction

Extract everything. With Python, Playwright, Pillow and Edge available, run `python -X utf8 pack.py` to regenerate summaries and verify the archive in a temporary directory. Use `python -X utf8 repeats.py` in a working copy to repeat the additional concurrency checks. It replaces repeats.csv. Timing varies. No inference is needed for either operation.

The study uses routed guidance from the frozen 2.13.7 package. No global skill installation or free-form discovery test was performed here. Keep raw model outputs in isolation.
