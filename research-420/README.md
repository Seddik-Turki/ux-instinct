# UX Instinct 2.18.10 candidate

The Lantern prompt in study 419 described a team that saves and restores earlier versions. The previous trigger recognized restore but missed restores. It delivered the 3D and chat checks without the mixed edition check. The original run is unchanged.

The new routing recognizes common forms of restore, recover, revert, bring back, roll back and load. It also handles additional negative expressions including doesn't restore. 31 focused development examples went from 18 correct to 31 correct. Only Lantern changed across 112 prior prompts. The inline cue there grew from 1,291 to 1,331 characters. The package passed 226 tests, plus 13 positive and four excluded prompts in a disposable installation. These tests cover activation. The observed app results for study 416 belong to version 2.18.7.

Run inflection.py, pack.py, regress.py and integration.py with the ZIP path for the last command. From release run python -m unittest discover. SHA-256 of the experimental ZIP is d51eaa2def0b8697a3011a2bb4888a1b1d2b4d5b3712e8ebca38b045bd6cc7e2.
