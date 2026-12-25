# Browser results

The primary table uses corrected probes for both rounds. All 200 request, injected prompt and answer hashes match. Each topic had one request repeated twice per arm. Each script faced three isolated tests.

| Arm | Builds | Feature | Behavior | Boundary | Total checks | Perfect builds | Mean guidance | Mean input | Mean output | Mean total |
|---|---|---|---|---|---|---|---|---|---|---|
| bare | 50 | 50 | 17 | 34 | 101 | 16 | 0.0 | 18482.2 | 152.3 | 18634.5 |
| routed | 50 | 50 | 50 | 50 | 150 | 50 | 61.5 | 18573.5 | 362.9 | 18936.4 |
| bare2 | 50 | 50 | 20 | 36 | 106 | 19 | 0.0 | 18437.5 | 154.7 | 18592.3 |
| routed2 | 50 | 50 | 50 | 50 | 150 | 50 | 61.5 | 18528.9 | 366.9 | 18895.8 |
| bare pooled | 100 | 100 | 37 | 70 | 207 | 35 | 0.0 | 18459.9 | 153.5 | 18613.4 |
| routed pooled | 100 | 100 | 100 | 100 | 300 | 100 | 61.5 | 18551.2 | 364.9 | 18916.1 |

## Per topic

Each score is out of six. The final column identifies missed probes in the guided builds. See fixtures.json for exact requests and assertions.

| Topic | Bare | Routed | Guidance tokens | Guided misses |
|---|---|---|---|---|
| navigation | 4 | 6 | 64 |  |
| edits | 4 | 6 | 64 |  |
| media | 4 | 6 | 66 |  |
| chat | 4 | 6 | 67 |  |
| dialog | 2 | 6 | 58 |  |
| tabs | 6 | 6 | 65 |  |
| suggestions | 2 | 6 | 63 |  |
| upload | 4 | 6 | 62 |  |
| sortable | 4 | 6 | 63 |  |
| gallery | 4 | 6 | 60 |  |
| calendar | 2 | 6 | 57 |  |
| checkout | 4 | 6 | 64 |  |
| menu | 5 | 6 | 62 |  |
| zoom | 4 | 6 | 60 |  |
| toast | 4 | 6 | 56 |  |
| auth | 4 | 6 | 58 |  |
| accordion | 6 | 6 | 60 |  |
| checkbox | 2 | 6 | 64 |  |
| radio | 2 | 6 | 62 |  |
| switch | 6 | 6 | 56 |  |
| slider | 4 | 6 | 63 |  |
| spinbutton | 2 | 6 | 61 |  |
| tree | 2 | 6 | 62 |  |
| grid | 4 | 6 | 64 |  |
| toolbar | 6 | 6 | 60 |  |
| tooltip | 4 | 6 | 67 |  |
| disclosure | 6 | 6 | 60 |  |
| splitter | 4 | 6 | 58 |  |
| listbox | 4 | 6 | 67 |  |
| table | 6 | 6 | 60 |  |
| pagination | 6 | 6 | 60 |  |
| search | 2 | 6 | 57 |  |
| validation | 4 | 6 | 63 |  |
| submit | 2 | 6 | 58 |  |
| password | 6 | 6 | 62 |  |
| otp | 2 | 6 | 68 |  |
| clipboard | 6 | 6 | 56 |  |
| undo | 2 | 6 | 60 |  |
| editor | 4 | 6 | 62 |  |
| shortcuts | 4 | 6 | 63 |  |
| skip | 6 | 6 | 63 |  |
| motion | 6 | 6 | 56 |  |
| video | 4 | 6 | 62 |  |
| infinite | 2 | 6 | 65 |  |
| feed | 6 | 6 | 61 |  |
| tags | 4 | 6 | 62 |  |
| rating | 4 | 6 | 60 |  |
| wizard | 6 | 6 | 62 |  |
| popover | 6 | 6 | 60 |  |
| timer | 6 | 6 | 63 |  |

Improved 35, tied 15, declined 0. All six guided checks passed on 50 topics.

## Original round-one scoring

The frozen tests initially clicked blank list space in some autocomplete builds, tried to click a skip link before focusing it and treated arbitrary HTML IDs as JavaScript parameter names. The corrected runner clicks nested actions, focuses the skip link first and restricts assertion variables to fixture-style IDs. Original records remain in scores/. No generated scripts changed.

bare originally passed 100/150.

routed originally passed 146/150.

## Costs

Core and all 50 cards together measure 1606 tokens. Selected requests measure 56 to 68. Guidance is estimated with o200k_base. Total usage sums reported input and output, counting cached input once. We did not send the whole library as a separate treatment.
