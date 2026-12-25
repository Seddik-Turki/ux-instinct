# Mixed-direction conversation checks · 2.17.53

[Candidate package](UX-Instinct-v2.17.53-candidate.zip) · [Interactive diagnostic](http://127.0.0.1:48731/238/Review)

The cue is for web conversations with explicit right-to-left language or direction requirements. Set direction on the text itself and handle paragraphs independently. A timestamp in the same element can change the detected direction. Test punctuation after sending as well as during composition. The default app layout stays intact.

An Arabic and English request previously sent some combined editor and chat briefs down the locale path, dropping focused undo and clearing a queued draft. The candidate retains the mixed workflow where applicable. The topic list and non-inline guidance are unchanged. Explicit payments, invoicing, currency and locale-switch requests keep the general route. Scope checks use English phrasing and cannot disambiguate every use of a language name.

| Prompt variants | 2.17.52 retained enqueue cue | 2.17.53 retained enqueue cue | 2.17.53 direction cue |
|---|---:|---:|---:|
| Original | 80 | 80 | 0 |
| Arabic and English | 40 | 80 | 80 |
| RTL text | 40 | 80 | 80 |
| Urdu | 80 | 80 | 80 |
| Hebrew | 80 | 80 | 80 |

Five known briefs with sixteen combinations each. All 320 modified cases also retain focused undo and fit 1,450 characters. All 80 originals are byte-identical in this sample. Related variants share wording and are correlated. These figures measure routing only. The candidate has neither been installed nor evaluated through new app generation.

Run build.py against the pinned study 236 archive, then python -m unittest discover -s release and check.py. Local regression checks passed 156 unit tests, 334 topic checks, 82 mixed cases, 45 venue cases, 28 offline cases and 13 integration prompts plus four exclusions. The earlier ambiguous “revise translation notes” classification remains, with 53/54 on that suite.

SHA-256 FDA2F109C7644967716337A2B8C097DDF525FD77D31FD3CEEB5450A236DCC1AB
