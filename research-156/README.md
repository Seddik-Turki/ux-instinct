# UX Instinct 2.17.30 candidate

This revision recognizes more editing and messaging combinations, including plural descriptions, editorial copy, wall labels, briefs and runbooks. It retries routing for explicit recipient phrasing within a mixed editing task. It retains exclusions for read-only material, chat history and metadata. Study 155 measures both improvements and misses. On reserved briefs the combined history cue reached five of eight positives with no false positives among eight exclusions.

The cue for Glasshouse is unchanged from 2.17.29 at 1,442 characters. Study 150 measures 2.17.28. Studies 153 and 154 document the frame focus repair and updated wording. No generated-app score is available for 2.17.30. No global settings changed.

The archive passed 119 unit tests, 334 archived cases, 52 routing checks and 17 disposable installation checks. Reproduce with prepare.py, build.py, coverage.py and integration.py UX-Instinct-v2.17.30-candidate.zip, then run unittest discovery in release. Study 155 provides the additional routing tests. Local dependencies include neighboring study folders.
