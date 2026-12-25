# Automatic activation · Browser results

All 106 fresh builds used Codex gpt-6.2-sol with the same frozen Chrome checks as the first experiment. No task prompt named the companion. Run hashes link [individual scores](scores.csv) to generated code. The optional project setup supplies guidance through AGENTS.md. It does not establish a native skill invocation.

## Dashboard · five builds per setup

Hosts = UI UX Pro Max plus UX Flow excerpts. Original = hosts with the first single-file skill installed. Discovery = hosts with renamed skill and updated metadata. Auto = discovery plus the project rule. Solo = project setup without host guidance. Generic and matched are the original short and detailed checklists added to hosts. Each test pair requires two observations.

| Setup | Pairs per build / 9 | Pairs / 45 | Frozen | Replay | Core / 35 | Hidden archive | Repeated commit | Error runs |
|---|---|---|---|---|---|---|---|---|
| bare | 7, 6, 6, 6, 6 | 31 | 68.9% | 68.9% | 35 | 5 | 2 | 0 |
| solo | 9, 9, 9, 9, 9 | 45 | 100.0% | 100.0% | 35 | 0 | 0 | 0 |
| pro | 4, 7, 6, 5, 4 | 26 | 57.8% | 64.4% | 35 | 5 | 0 | 5 |
| flow | 8, 8, 8, 8, 8 | 40 | 88.9% | 88.9% | 35 | 5 | 2 | 0 |
| hosts | 7, 5, 6, 6, 7 | 31 | 68.9% | 77.8% | 35 | 5 | 1 | 4 |
| generic | 7, 6, 8, 8, 5 | 34 | 75.6% | 82.2% | 35 | 4 | 0 | 2 |
| matched | 9, 9, 8, 9, 9 | 44 | 97.8% | 100.0% | 35 | 0 | 0 | 0 |
| original | 7, 7, 6, 6, 7 | 33 | 73.3% | 84.4% | 35 | 5 | 2 | 2 |
| discovery | 6, 8, 5, 5, 7 | 31 | 68.9% | 77.8% | 35 | 4 | 0 | 3 |
| auto | 8, 8, 9, 8, 9 | 42 | 93.3% | 100.0% | 35 | 0 | 0 | 0 |

## Change in dashboard score

| Comparison | Points | 95% bootstrap range | Blocks up | Down |
|---|---|---|---|---|
| auto vs hosts | +24.4 | +17.8 to +31.1 | 5 | 0 |
| auto vs original | +20.0 | +13.3 to +26.7 | 5 | 0 |
| auto vs discovery | +24.4 | +11.1 to +35.6 | 4 | 0 |
| discovery vs original | -4.4 | -11.1 to +4.4 | 1 | 3 |
| auto vs matched | -4.4 | -11.1 to +4.4 | 1 | 3 |
| solo vs bare | +31.1 | +26.7 to +33.3 | 5 | 0 |
| Auto vs hosts, replay | +22.2 | +15.6 to +28.9 | 5 | 0 |
| Auto vs hosts, omit selection boundary | +15.0 | +7.5 to +22.5 | 4 | 0 |
| Auto vs hosts, omit draft and late save | +17.1 | +8.6 to +25.7 | 4 | 0 |

Intervals resample five whole randomized block differences with replacement, using all 3,125 sequences. The model offered no common seed. Small samples make these descriptive ranges unstable. Identical observations produce zero-width ranges. These are exploratory comparisons on one fixture.

| Passing builds / 5 | bare | solo | pro | flow | hosts | generic | matched | original | discovery | auto |
|---|---|---|---|---|---|---|---|---|---|---|
| history | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| reload | 0 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| focus | 1 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| page selection | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| selection boundary | 0 | 5 | 0 | 0 | 0 | 1 | 5 | 0 | 1 | 5 |
| draft | 5 | 5 | 0 | 5 | 1 | 3 | 5 | 3 | 2 | 5 |
| repeat | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| recovery | 5 | 5 | 2 | 5 | 1 | 2 | 4 | 0 | 1 | 2 |
| late save | 5 | 5 | 1 | 5 | 4 | 3 | 5 | 5 | 2 | 5 |
| alternate | 0 | 0 | 3 | 0 | 4 | 3 | 1 | 5 | 4 | 3 |
| protected | 0 | 0 | 5 | 0 | 4 | 2 | 0 | 2 | 3 | 0 |
| failed replay | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Replay allows clear visible alternate error feedback outside the original status element when retry succeeded, input remained and nothing committed on failure. Protected counts retained drafts behind dismissed prompts. Frozen scores leave unavailable observations at zero. Hidden selections and intentional repeat saves can be valid in some products.

## Transfer · two independent builds per host and mode

### Viewer

| Host | Mode | Pairs | Core | Binding | Repeat | Errors |
|---|---|---|---|---|---|---|
| both | none | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| both | old | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| both | skill | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| both | project | 8/8 | 8/8 | 2/2 | 2/2 | 0 |
| pro | none | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| pro | project | 8/8 | 8/8 | 2/2 | 2/2 | 0 |
| flow | none | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| flow | project | 8/8 | 8/8 | 2/2 | 2/2 | 0 |
| impeccable | none | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| impeccable | project | 8/8 | 8/8 | 2/2 | 2/2 | 0 |
| vercel | none | 4/8 | 8/8 | 0/2 | 0/2 | 0 |
| vercel | project | 8/8 | 8/8 | 2/2 | 2/2 | 0 |

### Editor

| Host | Mode | Pairs | Core | Binding | Repeat | Errors |
|---|---|---|---|---|---|---|
| both | none | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| both | old | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| both | skill | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| both | project | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| pro | none | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| pro | project | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| flow | none | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| flow | project | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| impeccable | none | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| impeccable | project | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| vercel | none | 8/8 | 10/10 | 2/2 | 2/2 | 0 |
| vercel | project | 8/8 | 10/10 | 2/2 | 2/2 | 0 |

### Landing

| Host | Mode | Pairs | Core | Binding | Repeat | Errors |
|---|---|---|---|---|---|---|
| both | none | 2/2 | 4/4 | — | — | 0 |
| both | old | 2/2 | 4/4 | — | — | 0 |
| both | skill | 2/2 | 4/4 | — | — | 0 |
| both | project | 2/2 | 4/4 | — | — | 0 |

The viewer treats focused F as an expected shortcut. The editor already uses it for framing. Binding and repeat test overlapping behavior. A static page should stay unchanged. The old and skill modes were tested only with both hosts. Each host is supplied as pinned source excerpts, not its installed workflow.

## Trace evidence and overhead

| Mode | Builds | Read attempted | Content in trace | Failed commands | Mean input | Mean output | Mean seconds |
|---|---|---|---|---|---|---|---|
| none | 52 | 0 | 0 | 0 | 21561 | 1996 | 46.4 |
| old | 11 | 0 | 0 | 0 | 22830 | 1711 | 39.7 |
| skill | 11 | 0 | 0 | 0 | 22890 | 1804 | 43.2 |
| project | 32 | 0 | 0 | 0 | 22004 | 1252 | 31.8 |

These mode averages mix tasks. The same-prompt dashboard comparison is more useful for cost.

| Setup | Mean input | Mean output | Mean seconds |
|---|---|---|---|
| hosts | 23443 | 3405 | 75.1 |
| original | 23624 | 3291 | 71.0 |
| discovery | 23627 | 3492 | 78.7 |
| auto | 24600 | 3395 | 77.2 |

A read attempt means a recorded tool event mentioned a skill name or SKILL.md. Content means a distinctive guide phrase appeared in a recorded tool event. Neither is an exhaustive log of model context. Project instructions arrive without a read command. CLI input includes prompt overhead, caching and any repeated turns. No price was returned.

## Diagnostics outside the 106 builds

| Installation | Name listed | Random project label recovered |
|---|---|---|
| project | True | True |
| skill | True | False |
| old | True | False |
| none | False | False |

Only the project probe had a random verification label appended to its instructions. It was never in the prompt. This checks availability in a separate session. See [probe results](probes.json).

| Pointer only | Attempts | Failed reads | Pairs passed |
|---|---|---|---|
| viewer | 2 | 2 | 2 |
| editor | 1 | 1 | 4 |
| landing | 0 | 0 | 1 |

The pointer-only diagnostic asked the agent via project policy to open a file. The read-only CLI could reject the request. We removed Markdown code fences before rescoring those three original outputs, with the same extraction as the main harness. No model regeneration was involved.
