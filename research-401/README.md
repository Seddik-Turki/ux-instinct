# Retiring a shared draft · 2.18.4

The first Sol assisted app from 400 treated a matching Send receipt as too old because the revision was equal. Each Send also created a new storage key even for the exact same draft. diagnose.py runs the unmodified build plus three local diagnostic copies through the same two-tab procedure in Edge. No diagnostic copy is used as a generated result.

| Diagnostic | Original composer after remote delivery | Copies after stale retry if enabled | Copies after typing the same text again |
| --- | --- | ---: | ---: |
| Original | Stale | 2 | 3 |
| Accept a matching receipt | Empty | 1 | 2 |
| Store by draft revision | Stale | 1 | 2 |
| Both changes | Empty | 1 | 2 |

See diagnosis.json. A stable localStorage key limits duplicate visible records in this fixture. It does not establish atomic delivery, correct update ordering or server idempotency. The two changes address different user-visible failures.

The new cue adds a shared revision ID, a recheck when committing, remote retirement of matching text and history even with focus, preserving newer edits and assigning a new identity on intentional retyping. Only the existing multi-prose chat branch with cross-tab preservation changes. This is an experimental candidate. No global installation.

Run patch.py and pack.py, then regress.py, unittest discovery in release and integration.py with the archive path. 222 unit tests, 13 integration briefs and four exclusions passed. Of 104 historical brief files, only the two identical Relay briefs changed (1254 to 1397 characters). Digest 733d0e4d41a0885b303c34487f17c4e4c590adebe222d46c54983926e95d35ad.
