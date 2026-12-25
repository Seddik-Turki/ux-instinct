# Routing experiment 2.14.1

[Inspect fresh requests and selected guidance](../research-60/Compare.html) · [Frozen experiment](UX-Instinct-v2.14.1-experiment.zip)

The narrow rules improved close examples and transferred poorly to new scenarios. This remains a research build. Keep the Round 58 app trial attributed to 2.14.0.

| Set | 2.14.0 intended | 2.14.1 intended | 2.14.0 exclusions | 2.14.1 exclusions |
|---|---:|---:|---:|---:|
| Contrast pairs used for development | 6/22 | 22/22 | 18/22 | 22/22 |
| Previous Sol requests used for development | 17/24 | 24/24 | 7/8 | 8/8 |
| Previous Astra replay | 23/24 | 23/24 | 8/8 | 8/8 |
| New descriptions phrased by Astra | 7/24 | 7/24 | 22/24 | 22/24 |
| Same new descriptions rephrased by Sol in Round 60 | 6/24 | 6/24 | 20/24 | 20/24 |

Exclusions test only whether one specified topic stayed out of the result. A directory search may still warrant generic search guidance. The 24 new descriptions cover 12 interactions and 12 contrasting tasks, each with a short request and a fuller one. Generators received no expected IDs or router implementation. The later Sol wording was generated in another session after Round 60's separate guide had been frozen.

The changes connect partial responses to automatic saving and resumption, find references to past messages and distinguish moving props from moving a camera. In the fresh tests, novel requests about memoirs, forgotten remarks, dated drafts, and 3D sets exposed the limits of writing more phrase rules. One should also check for action-dependent terms before matching posters and illustrations.

All 66 tests passed on a clean extraction, including 44 contrast cases and the existing language tests. All 334 previous routing checks passed. A disposable project received checks for 13 app prompts, ignored four exclusions, and retained its prior hook on removal.

Run python -X utf8 package.py with earlier rounds in place to reproduce the ZIP. The package contains the local router, skill, documentation and tests. The project research scripts and generated responses are excluded. SHA-256 is 8e361e636732461b222a22539b91877d08cc8fdb9190f6950a2103845a68da6d.
