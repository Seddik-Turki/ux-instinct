# UX Instinct v2.3 · Implementation review

[Blind A/B review](Compare.html) · [Scenario checks](holdout.md) · [Per-check evidence](checks.csv) · [Browser observations](runtime.csv) · [Activation](activation.csv)

**Spoilers below.** These are automated estimates of support in the generated code. User votes and actual end-to-end task success are separate measurements. An uncertain assessment earns no support credit and appears separately in the data. No manual preference has been inferred.

Each row compares matched builds. Each build has four equally weighted criteria. Each app has six pairs. The last column counts pairs where the skill build has more, equal or fewer supported criteria. Percentage points measure the difference in support rates.

| Group | Alone | With skill | Change (pp) | Wins / ties / losses |
|---|---:|---:|---:|---:|
| All | 122/288 (42.4%) | 220/288 (76.4%) | +34.0 | 54 / 17 / 1 |
| gpt-6.2-astra | 62/144 (43.1%) | 114/144 (79.2%) | +36.1 | 29 / 6 / 1 |
| gpt-6.1-sol | 60/144 (41.7%) | 106/144 (73.6%) | +31.9 | 25 / 11 / 0 |
| Mooring | 0/24 (0.0%) | 21/24 (87.5%) | +87.5 | 6 / 0 / 0 |
| Lantern | 2/24 (8.3%) | 5/24 (20.8%) | +12.5 | 3 / 3 / 0 |
| Relief | 7/24 (29.2%) | 12/24 (50.0%) | +20.8 | 5 / 1 / 0 |
| Foundry | 5/24 (20.8%) | 22/24 (91.7%) | +70.8 | 6 / 0 / 0 |
| Courier | 11/24 (45.8%) | 23/24 (95.8%) | +50.0 | 6 / 0 / 0 |
| Tide | 23/24 (95.8%) | 24/24 (100.0%) | +4.2 | 1 / 5 / 0 |
| Signal | 18/24 (75.0%) | 23/24 (95.8%) | +20.8 | 4 / 2 / 0 |
| Ledger | 6/24 (25.0%) | 15/24 (62.5%) | +37.5 | 5 / 1 / 0 |
| Audition | 11/24 (45.8%) | 15/24 (62.5%) | +16.7 | 3 / 3 / 0 |
| Cutroom | 7/24 (29.2%) | 15/24 (62.5%) | +33.3 | 6 / 0 / 0 |
| Archive | 16/24 (66.7%) | 21/24 (87.5%) | +20.8 | 3 / 2 / 1 |
| Atelier | 16/24 (66.7%) | 24/24 (100.0%) | +33.3 | 6 / 0 / 0 |
| Repeat 1 | 38/96 (39.6%) | 75/96 (78.1%) | +38.5 | 19 / 5 / 0 |
| Repeat 2 | 40/96 (41.7%) | 74/96 (77.1%) | +35.4 | 19 / 5 / 0 |
| Repeat 3 | 44/96 (45.8%) | 71/96 (74.0%) | +28.1 | 16 / 7 / 1 |

## Evidence and cost

- Alone had 122 supported, 143 missing and 23 uncertain. Mean output was 2,627 tokens. Mean injected guidance was 0 characters. 0 builds logged page errors during inspection. 2 exceeded the 375 px viewport by more than two CSS pixels.
- Skill had 220 supported, 52 missing and 16 uncertain. Mean output was 2,851 tokens. Mean injected guidance was 787 characters. 0 builds logged page errors during inspection. 3 exceeded the 375 px viewport by more than two CSS pixels.

The input counts in builds.csv include Codex runtime context and caching. Guidance length is measured directly on the text injected by the hook. Generation and grading ran in separate ephemeral sessions. The sole code reviewer model was GPT-6.2 Astra. This may favor its own coding style. The rubric, individual files and reviewer reasoning are available for checking specific disagreements. Repeats share prompts and model families. Treat differences as descriptive.

## Checks with the largest changes

- **Mooring 1** · 0/6 → 6/6. Select the first page. Exactly R01, R02 and R04 enter the selection. The locked row never changes.
- **Mooring 2** · 0/6 → 6/6. Go to page two. With cross-page selection, add R05, return and deselect page one. Only R05 remains. With page-only selection, confirm the scope is clear and the checkmarks reset on navigation. Return to page one and verify no stale selection.
- **Foundry 1** · 0/6 → 6/6. Search for coil for K2. A, B and C are available and D is excluded or clearly marked incompatible. A substring match alone fails.
- **Foundry 2** · 0/6 → 6/6. Filter coils by red and blue and compatibility K2. The complete matching set is A and B.
- **Courier 3** · 0/6 → 6/6. Enter 7 Fern Walk despite the directory miss. Reuse it for billing, then change billing to 9 Fern Walk. Shipping stays at 7.
- **Ledger 1** · 0/6 → 6/6. Switch to Arabic and sort on ID. The header, row cells and sort target stay aligned in the intended reading order.

## Checks with the least support in the skill arm

- **Audition 2** · 5/6 → 0/6. Reset, enter the first two digits and request a new code. Replace the old value using a single paste of 090012. Verify no stale digits or duplicate sessions.
- **Lantern 3** · 2/6 → 0/6. Draft a cast message with cue.txt, then type a different crew message. Revisit Cast. Body and attachment must match Cast, with no transfer to Crew.
- **Lantern 2** · 0/6 → 0/6. While reading C090, load older history. C090 remains in view at the same offset within one text line.
- **Lantern 4** · 0/6 → 0/6. Reduce the viewport to 375 × 320 while composing. Verify destination and send remain reachable and only the displayed room receives the message.
- **Relief 2** · 0/6 → 0/6. With focus in the viewer and default bindings, try F and the visible presentation control. Both enter the same fullscreen state. Escape exits in a supported browser.
- **Relief 4** · 0/6 → 0/6. Change pivot, pan and zoom. Restore the starting camera and compare projected object bounds to the initial view within two pixels. The committed title remains Reef.

See [the protocol and limitations](METHOD.md) before interpreting the table. The generated applications and the reviewers received different inputs. No labels were sent to the reviewers.

## Reviewer sensitivity

Some decisions treated test setup as a product requirement. For example, resetting between registration attempts means the harness starts fresh. It does not require a visible reset button. A second blinded source review clarified this for all 36 builds in the three affected scenarios. Changing only the three criteria beginning with Reset or From reset yields **123/288 (42.7%) without and 230/288 (79.9%) with guidance**. This rerun also includes ordinary reviewer variation. The original analysis above is preserved. See [both readings](sensitivity.csv).

## What ran in Edge

Each cell counts observed signals out of six attempts per condition. A signal is narrower than the full four-part manual workflow. For example, fullscreen on F does not verify the separate presentation button or Escape. Text matches can miss equivalent wording or detect unrelated text. Neither counts as a user preference. In three furniture builds no cart action was found and the post-cart probe was inconclusive.

| Scenario | Browser signal | Alone | With skill |
|---|---|---:|---:|
| Mooring | Checkbox or selection control detected | 0/6 | 6/6 |
| Mooring | First-page eligible checkbox pattern and page switch | 0/6 | 6/6 |
| Lantern | Room-specific text draft restored | 6/6 | 6/6 |
| Lantern | Quote jump loaded neighboring message IDs | 5/6 | 6/6 |
| Relief | F entered browser fullscreen after viewer click | 0/6 | 6/6 |
| Relief | Title accepted Reef without fullscreen | 6/6 | 6/6 |
| Foundry | Unknown model message after valid query | 0/6 | 6/6 |
| Foundry | Three expected part lengths found across pages | 0/6 | 6/6 |
| Courier | Collection payment and price visible | 6/6 | 6/6 |
| Courier | Reached collection review with final action | 6/6 | 6/6 |
| Tide | Yesterday values after rapid range changes | 4/6 | 6/6 |
| Tide | Text near South indicates threshold exception | 6/6 | 6/6 |
| Signal | Missing time warning after spring gap attempt | 4/6 | 4/6 |
| Signal | Birthday input stable on zone change | 2/6 | 4/6 |
| Ledger | Arabic switched computed reading direction | 6/6 | 6/6 |
| Ledger | RTL table header aligned with first row | 6/6 | 6/6 |
| Audition | Full code paste reached registration | 6/6 | 6/6 |
| Audition | Replacement paste reached registration | 6/6 | 6/6 |
| Cutroom | Reverse control detected after proposal | 0/6 | 6/6 |
| Cutroom | Reversal restored first cue and kept Fir | 0/6 | 6/6 |
| Archive | Processing then retry and ready text | 4/6 | 6/6 |
| Archive | Published text after retry | 4/6 | 6/6 |
| Atelier | Ash selection displayed 160 | 6/6 | 6/6 |
| Atelier | Ash and 160 visible after cart action | 3/6 | 6/6 |

[Inspect browser evidence and code review together](Review.html) · [Diagnostic counts including inconclusive probes](diagnostics.csv)
