# Recovery in standalone planners · 2.17.37

This revision addresses the five misses from 179 and puts object movement ahead of media controls for a selectable scene tree. The 12 follow-up prompts now pass and the original 28 still pass. Both sets are development data after tuning.

Limelight in 177 showed a recovery gap. The new cue asks for project-specific saving of finished movements when appropriate. It excludes temporary, private and explicitly managed storage examples in new_tests.txt. The hook grew from 1,097 to 1,290 characters for Limelight. Pattern matching cannot infer every privacy or reset requirement. Test the behavior of the generated apps before adoption.

132 unit tests passed, including two new tests. The two stage-planner expectations include the exact new sentence. Coverage and installation results are in coverage.log and install.log. To reproduce with adjacent folders present, run python build.py, python cases.py 180, python independent.py and python coverage.py. Use python -m unittest discover in release. Study 181 measures behavior on the same brief using historical comparisons.
