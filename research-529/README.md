# Automatic readability check · candidate 2.18.40

The inline benchmark uses a generated instruction. Updating the portable reference alone in 2.18.39 left that instruction unchanged. The new inline version asks for small text contrast of at least 4.5:1 in supported conversations and adjustable 3D scenes when space permits. The longer form also reminds the agent to keep visual hierarchy. It adds no controls and prescribes no palette. The [local evidence](../research-528/README.md) covers secondary labels in the prior apps.

## What was checked

- build.py verifies the input ZIP and modifies both router copies and user-facing documentation. It adds three tests from checks.py. The portable reference and default lookup remain as in 2.18.39. No installation was changed.
- verify.py compares the previous and new router on 128 earlier briefs plus two pilot briefs. All 130 preserved automatic activation status and default lookup text. 25 changed inline instructions. Eleven append the new check directly. Fourteen use some shorter wording. The compact form can shorten the redo example, remote-edit guard and tab sync wording. The order of the two redo steps is now expressed by a comma in the most constrained case. Model interpretation needs testing. The longest instruction was 1,449 characters. delta.json lists previous length, new length, change flag and whether the new text starts with the full old instruction.
- The Plinth, Marquee and Fieldwork inputs match the prompt digests from the completed benchmark. These and both pending pilot briefs delivered the check through both hook-inline executables. The five .txt files show their actual outputs. The long form was 58 extra characters for four briefs. The mixed Marquee brief gained three characters net.
- All 270 local regression tests passed. The portable skill passed quick_validate. These checks establish delivery and local behavior only. Other prompt variants can exhaust the budget and receive no contrast instruction.

## Study boundary

The original [blind review](http://127.0.0.1:48731/518/Review) and [revision review](http://127.0.0.1:48731/519/Review) still compare the completed generations. The planned 16-attempt comparison remains pinned to 2.18.37. Its dry run used a stub. Neither study evaluates the new inline check. A future evaluation should name the tested version before generation, keep model and skill hidden, retain opening preference and interaction outcomes separately and compare contrast within each model. No new hosted calls or human ratings were produced by this change.

Archive SHA-256 57eb77b9a986d2270522b7a12fb8dacdc8af059828e2822f9f636ebb428bce62
