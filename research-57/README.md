# UX Instinct 2.14.0 preview • routing study

[Inspect the prompts and guidance](Compare.html) · [Download the frozen preview](UX-Instinct-v2.14.0-preview.zip) · [Try earlier blind app pairs](../research-51/Start.html)

The experiment changes English routing while keeping the behavior cards from 2.13.8 identical. The preview connects an action with its object, such as working on a novel, searching conversations or moving a prop. It also filters promotional copy. The skill remains design first. The selected advice belongs after the initial visual draft.

## Results

Each cell shows requests that received their intended topic, then exclusions that avoided a specified unwanted topic. Other topics could still appear. The two phrasings of a project are correlated. These are synthetic project descriptions with explicit subject matter, not a sample of live user traffic.

| Set | 2.13.8 | First revision | Frozen preview |
|---|---|---|---|
| Development examples | 8/24 and 9/12 | 24/24 and 12/12 | 24/24 and 12/12 |
| Development challenge | 7/22 and 11/15 | 22/22 and 15/15 | 22/22 and 15/15 |
| Astra wording | 7/24 and 6/8 | 8/24 and 6/8 | 23/24 and 8/8 |
| Fresh Sol wording | 10/24 and 7/8 | 12/24 and 7/8 | 17/24 and 7/8 |

Astra wrote its requests after the first revision was frozen. I reviewed those failures before developing the preview. Sol wrote fresh wording for the same 16 project descriptions after the preview was frozen. Neither generator received the router, tests or previous requests. Each produced a short request and a fuller brief. Only Sol wording was unseen by the final preview. The two generators differ, so compare across versions in a single row.

The preview missed both Sol phrasings of partial form recovery and focus on a 3D part. It also missed one offline delivery request, one search across channels and one object transformation. It treated a static promo as a chat app. A generic offline send request in the Astra set lacked a messaging context and remained a miss. Broader matching risks suggesting chat in an email client. Keep the ambiguity visible. The extra matches do not establish UX improvements or user preference.

## Checks

- All 65 unit tests passed in a clean extraction. The natural language test includes 88 subcases. Both versions passed 334 earlier topic checks. Nine prior app prompts retained key guidance.
- A temporary installation delivered matching portable and hook output for 13 prompts, skipped four exclusions and restored the pre-existing hook. Median hook time was 133.6 ms on this machine. This measures the local command path only.
- The preview never exceeded four topics or 1,450 characters of rendered guidance in these cases. These are character counts. Model tokenization varies.
- Offline Edge opened all 137 cases at 390 and 1280 pixels with the guidance expanded and checked navigation and filters.
- Preview SHA-256 is 8b82bfd4b058a4d66a2ad711b7fa34019d07cfe0c7a7a3b890664105394d7cff. Router SHA-256 starts d46b367d. The first revision starts e2466f99. See manifest.json for each file.

## Local reproduction

With the earlier study directories in place, run python -X utf8 build.py then python -X utf8 bundle.py. Run python -X utf8 lab.py to replay the saved synthetic prompts. Run verify.py with Playwright and Edge available. No hosted model is needed for replay. Preserve first-pass and the generator responses for provenance. The skill ZIP omits model responses, the study harness and project data. The comparison page works standalone apart from the relative link to older app pairs.
