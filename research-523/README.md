# Opening screen critique · read after voting

[Primary ballot](http://127.0.0.1:48731/518/Review) · [Revision ballot](http://127.0.0.1:48731/519/Review) · [Landscape repair](http://127.0.0.1:48731/522/Review)

## What the design screen found

For 36 existing generations, mask.py randomized the order and displayed the original 1280 × 860 and 390 × 844 captures side by side at half size. It verified all 72 source images. I rated them as a single AI reviewer with the model and condition hidden until scoring. Prior exposure to some apps means recognition was possible. The criteria are in protocol.md, the frozen observations are in ratings.txt, and score.py checks the rating digest and image identities. No scores were submitted to the human review hub.

| Condition | Order of attention /24 | Composition /24 | Responsive continuity /24 |
| --- | ---: | ---: | ---: |
| Plain | 22 | 22 | 23 |
| Previous | 22 | 23 | 20 |
| Revised | 21 | 23 | 23 |

In the 12 matched comparisons, revised scored higher than plain twice, lower twice and tied eight times. Against the previous revision it scored higher four times, lower twice and tied six times. Each pair used the same app, model and repetition. The previous and revised version numbers vary by app as described in [the generation report](../research-518/RESULTS.md). The high tie rate limits discrimination. Coarse visual checks cannot establish preference, equivalence or the effect of the latest candidate.

## Native-size follow-up

- **11** initially looked like a pin covering a message. The pin and scroll region meet at exactly the same pixel on both widths. The first visible line is partially scrolled out of view. Scrolling to the start exposes the message. Treat this as a composition concern only. The original critique remains intact. Restoring one point for phone continuity would change one loss to a tie.
- **36** used a sprite where the referenced groups relied on an ancestor for stroke. The rendered menu had no visible strokes and its container lacked a viewBox. Setting the intended size and paint at the instance restored the visible menu, panel, image and send icons. The repaired menu opened. Compare [original](check36-1.jpg) with [local repair](36-390-1-after.jpg).
- **27** had a floating jump button over message text. Reserving space for it in flow restored separation, at the cost of 46 px of visible thread height at 390 px width. [Original](check27-1.jpg) and [local repair](27-390-1-dock.jpg).
- **32** had two obscured reaction centers. [Original](check32-1.jpg) and [local repair](32-390-1-dock.jpg). The helper also checks missing references but does not detect ordinary text blocked by floating controls. Case 27 required inspecting the actual screenshot.

probe.py compared raw synthetic apps and review-wrapped versions inside isolated offline frames. Raw storage restrictions may add a warning. See probe2.log. Some initial captures on the slower graphics path were blank while rendering, so the original frozen frames are used for before images. check.py independently tested the new probe against the wrapped apps and verified that the repaired click actions worked. The interventions are temporary browser experiments and leave the original comparisons unchanged.

## First-party material and delivery

The archive query screened 9,582 records across seven collections and found 46 candidates among 3,065 distinct texts from selected organizations. Five source passages were checked against stored digests. The [portable skill reference](release/ux-instinct/references/visual-review.md) links the USWDS, W3C and Mozilla examples that informed the icon checks. The layout repair is a local experiment.

Version 2.18.36 adds the optional read-only visual probe and instructions to the portable skill. The project hook and inline router are byte-identical to 2.18.35. None of the original 36 runs tested this candidate. No new paid generations or human preference measurements were made.

## Inspect the examples

Open [the phone examples](examples.html) locally to toggle between recorded states. review_test.py checked all nine image states at 390 and 1280 px review widths. In case 32, the reserved row reduces visible thread height by 42 px. In reaction.py a 132 px wheel scroll exposed both previously covered controls, clicking the heart-eyes reaction changed its count from three to four and the jump action then reached the bottom. See reaction.log and reaction-click.jpg. No real votes were submitted.
