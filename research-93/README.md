# Cuehouse · Study 93

[No skill vs revised](http://127.0.0.1:48731/93/Review) · [Previous vs revised](http://127.0.0.1:48731/93/Revision)

Rate appearance first. Choose After redo, open Glass Garden and check whether Rose 235 has escaped Moon Hotel. Try After send in Moon Hotel. Fern 905 should appear once in the thread with an empty composer. These are replays of local storage after the interaction. They cannot restore browser undo stacks. Use Fresh start for manual testing.

Use Submit votes or Ctrl+Enter on the local review site to save rated pairs. You can update a partial ballot. The standalone HTML files have local ballots and CSV backup only.

## Results in Edge

Two models, one output per condition per model. The four earlier builds are from study 92. The new inline guidance was frozen before generating two follow-ups to the same synthetic prompt. This is a targeted regression test with historical comparisons. It cannot establish reliability on new apps or visual preference.

| Passed | No skill | 2.17.3 | 2.17.4 |
|---|---|---|---|
| Prevent wrong-cast send after undo and redo | 0/2 | 0/2 | 2/2 |
| Reverse switch with empty target | 0/2 | 0/2 | 2/2 |
| Keep an existing target draft | 2/2 | 2/2 | 2/2 |
| Keep composer clear through undo, redo and reopening after send | 0/2 | 0/2 | 2/2 |
| Exclude simulated uncommitted input in both fields | 0/2 | 2/2 | 2/2 |
| Undo independently by field within one production | 0/2 | 0/2 | 0/2 |

For the primary check, edit notes then type a chat draft, switch productions, undo in notes and redo in the composer. Inspect the target, re-open and test sending the misplaced text in the synthetic app. No real messages leave the browser. Both revised apps also passed the offline queue and draft checks. The Sol control reverted to Online so its offline delivery result is blank. Composition tests use simulated events.

In checks.csv, control, candidate and mixed refer to the three columns respectively. leaked, wrongCast, persisted and draftPersisted indicate failures. loaded refers to successful detailed lookups. Both new builds received proposed.txt through the automatic inline adapter. No design skill was added. No live installation was changed. The candidate archive passed 87 tests, 334 historical checks and isolated installation probes. See the logs and freeze manifest. Input token counts include model context and tool calls.

