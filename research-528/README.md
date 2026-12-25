# Secondary text · read after voting

All 36 existing generated apps from the Plinth, Marquee and Fieldwork trials were opened at 390 × 844 and 1280 × 860 in offline Edge. Each app contributes two related observations. This is a retrospective screen of specific visible text. It cannot establish perceived quality, WCAG conformance or general model rankings.

| Condition | Screens with a flag | Text nodes below threshold / scored | Screens with flagged actionable text |
| --- | ---: | ---: | ---: |
| Plain | 12/24 | 153/912 | 9 |
| Previous | 12/24 | 146/842 | 10 |
| Revised | 12/24 | 145/881 | 10 |

Every Astra 6.3 opening had a flag (444 of 1,189 scored nodes), including all 12 plain openings. Sol 6.2 had none in 1,446 scored nodes. The small set shares visual briefs and patterns, and counts depend on the content each app renders. Do not infer that the skill caused or fixed the difference. Check each model separately on fresh tasks. Keep visual preference and legibility separate in the ballot.

## Local changes

[Chat before](509-before.png) · [Chat after](509-after.png) · [Stage before](515-before.png) · [Stage after](515-after.png)

Two selected Astra phone views, one plain and one revised. For the measured labels, adjust the existing RGB toward black or white in small increments until the predicted ratio reaches 4.6. All 17 targeted nodes changed pixels and measured above 4.5 in a fresh sample. All candidate text rectangles stayed unchanged. This does not check all inherited icon colors or prove a human preference. The local overrides are demonstrations only.

## Reproduction and limits

1. Run archive.py and read_sources.py against the local archive. The scan matched 86 of 12,053 distinct allowlisted texts in 20,966 rows. Six excerpts were verified by digest. [Guidance and references](guidance.md) cover USWDS, NHS and GOV.UK.
2. Run contrast.py, then repeat.py for empty measurements. Four initial views had no usable samples and were recaptured after waiting for paint. Initial JSON is preserved with an .initial suffix. No generation was repeated. Source hashes and render identities are checked against the original receipts. 
3. sample.js collects fully on-screen HTML text rectangles with an unobstructed center and opaque foreground. contrast.py compares screenshots with and without text fill and requires a uniform background on at least 97% of changed pixels, with at least 12 changed pixels. It computes sRGB relative luminance contrast from the computed fill and sampled background. The cutoff is 4.5 for regular text and 3 for 24 px or larger or bold at 18.67 px or larger. It skips recognized disabled controls, opacity, shadows, filters, SVG and canvas. Decorative text, logos and custom disabled states can still be flagged. Treat these as review candidates. The tool does not check placeholder text, focus states or interacting with the page.
4. Run repair.py then report.py. Each DOM text node is counted once per screen at its lowest scored ratio. Of 2,674 candidates, 2,635 yielded measurements. Actionable includes labels, anchors, buttons and role tabs. See totals.json for the complete split.
5. package_review.py builds the 2.18.39 candidate from 2.18.38. Only the optional visual review reference, README and INSTALL changed. The 267 local regression tests passed. No new model test has used this reference. The frozen pilot, active ballots and automatic guidance are unchanged.
