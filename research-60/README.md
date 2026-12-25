# Can a short interaction guide bridge unfamiliar phrasing?

[Compare 96 requests offline](Compare.html) · [Read the guide](map.txt) · [Review the apps from the earlier preview](../research-58/Start.html)

The fresh requests in Round 59 exposed a limit of matching words. A guide with 22 topic IDs let each model choose the correct topic in all 24 positive requests on a second set of phrasings. Both skipped the precise unwanted topic in all 24 negative probes. The test asked for classification explicitly. It leaves actual invocation open.

## Held-out wording

| Method | Intended topic | Avoided unwanted topic | No topic on exclusion | Mean IDs per request |
|---|---:|---:|---:|---:|
| 2.14.0 rules | 6/24 | 20/24 | 16/24 | 0.71 |
| 2.14.1 rules | 6/24 | 20/24 | 16/24 | 0.73 |
| Guide with Sol | 24/24 | 24/24 | 20/24 | 0.60 |
| Guide with Astra | 24/24 | 24/24 | 20/24 | 0.58 |

A directory of chat rooms can need generic search without searching messages. A sculpture tour can use a camera while all objects stay fixed. In each such example a useful route can count as a correct exclusion.

## Earlier diagnostic wording

The rules selected 7/24 and avoided 22/24 on both versions. Both models with the guide selected 24/24 and avoided 24/24. The earlier examples informed guide design. Keep the diagnostic separate from the held-out wording. Short and longer phrasings come from 24 shared descriptions, comprising 12 positive and 12 exclusion scenarios. These two sets do not measure 96 independent tasks. The map names the tested concepts, which is an easier task than discovering a workflow in a long request.

## Procedure and limits

Each model received one shuffled batch of 48 synthetic requests at a time with a frozen guide. Each could select at most three topic IDs per request. Each call used a fresh temporary working directory. No expected IDs, output from the other model, or executable router was supplied. The wording generator saw only descriptions. Both models produced valid answers in both batches. The local renderer retained all expected matches within the 1,450-character limit. Compare shows the rendered guidance each choice could load. It does not claim a live tool call. Advice to use the host model for semantic matching is still experimental.

Run python -X utf8 compare.py from this folder to rebuild the page from saved decisions. Run verify.py with Playwright and Edge to inspect the local page. Both model choices, all requests, topic badges and expanded guidance were checked at 390 and 1280 pixels.

The map is an addition to the current catalog. It covers only a subset of the skill. A future release should preserve deterministic behavior for workflows outside this map, count errors in real use and test design preference separately from interaction results.
