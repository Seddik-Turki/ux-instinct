# Notes and chat without version history

Version 2.17.19 adds guidance when the brief requests editable prose alongside chat but does not request a version history. The instructions protect the active field's undo stack and unsent text. They only ask for reconnect checks when the outbox is active. There is no new toolbar or history browser in the instructions.

In the initial 24 synthetic prompts, 2.17.18 identified none of the 12 intended matches and avoided all 12 distractors. Version 2.17.19 matched all 24 labels. A second 20-case set exposed ambiguous wording including disabled chat and text sent as a message. The first revision matched 9/20. After adjustment those same examples passed 20/20 as regression checks. See cases.json, extra.json and recheck.json. This tests the presence of the focused-undo instruction only. It does not certify every other topic selected in the same prompt. Recognition is English-specific.

The final candidate passed 111 unit tests, 334 historical routing tests and 13 installation prompts with four exclusions in a temporary project. The exact Soundcheck, Bayline and Cuehouse guidance was unchanged. No live installation was modified. See study 119 for the separate generated-app test on the Folklore development prompt.
