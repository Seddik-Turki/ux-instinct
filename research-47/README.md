# Round 47 · Scope candidate

The 2.13.6 archive passed 61 unit tests and 216 regression combinations. Those combinations share templates. They were available while tuning the candidate.

The separate external.json file contains 24 new synthetic cases authored after the archive was built. Run python external.py to compare 2.13.2, 2.13.4, 2.13.5 and 2.13.6. They returned the expected pair of review and autocomplete decisions on 13, 17, 18 and 19 prompts respectively.

A stricter rule for named editors helped some unrelated tools, but it dropped thesis and book editors. A transcript editor was mistaken for a request involving a transcript. The router still overreaches on furniture placement and CAD. This calls for testing full instructions rather than expanding a list of nouns indefinitely.

The version remains a local test candidate. See the accompanying bench.json for the actual topics and length returned by each version. No generated app result is attributed to this version yet.
