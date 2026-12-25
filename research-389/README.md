# Direct vent manipulation · UX Instinct 2.17.98 candidate

The frozen Canopy brief in 388 yielded a generic 538-character cue that missed the angular path. No host-side command was available in this code-only trial. The revised inline hook on that same input returns 1,291 characters with angular and messaging guidance. The follow-up in 390 is a development test using that known prompt.

The first change passed 28/29 local cases. The ambiguous failure specifies a noninteractive diagram and separately requests manual vent tilting. The router treats that diagram as a reference. Retained as a failure because the expected result was frozen before testing. The first additional test set scored 15/20 with misses on handle and edge wording, a quoted instruction and an automated controller. The revised version passes 20/20 after tuning. These examples are regression cases. See initial-holdout.csv and holdout.csv.

Rebuild with patch.py, evaluate.py, holdout.py and pack.py. The archived first attempt is in initial. The final archive passed 216 unit tests in release and 13 integration cases with four exclusions via integration.py. regress.py confirms 95 prior rotation cases, unchanged cues on 98 previous briefs and one intended change on Canopy. Archive SHA-256 0734fab07379ad7c0ec4344441e51ce138a538a21eb0e47bb0671bcc8b3a4bd7. Local candidate only.

## New wording after freezing

transfer.py adds 20 examples held apart from the changes. Direct manipulation detection rose from 1/10 to 8/10. Correct rejection of passive or unrelated prompts fell from 9/10 to 8/10. See transfer.csv. Remaining overactivation involves a recording and an instructional caption. Remaining misses involve hatches and lids. No tuning on this final set in 2.17.98.
