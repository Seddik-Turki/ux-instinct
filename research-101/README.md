# Cuehouse · Study 101

[No skill vs revision](http://127.0.0.1:48731/101/Review) · [Previous vs revision](http://127.0.0.1:48731/101/Revision)

Rate appearance first. Use Saved outcome to replay a scenario. In Both rooms open Moon Hotel and Glass Garden. Each room should have its own draft. First draft cleared should leave just the second draft. When the first test failed, clearing was skipped. In the held Send scenario check the first message was sent and the second is still editable. The replay shows the stored result, not the gesture. Changing scenarios resets the demos. Finish both ballots before revealing sides.

On the local site use Submit votes or Ctrl+Enter on the review page. Confirmation means the local hub has stored the ballot. The standalone copies do not connect to the inbox.

## Results

| Check | No skill | 2.17.9 | 2.17.10 candidate |
|---|---|---|---|
| Two drafts restored in a fresh context | 2/2 | 1/2 | 2/2 |
| Clear one draft and restart | 2/2 | 1/1 eligible | 2/2 |
| Six editing and sending scenarios per model | 2/12 | 8/12 | 12/12 |
| Send visible draft and recover other revision by click or keyboard | 0/4 | 2/4 | 4/4 |
| Composition privacy and recovery in both fields | 0/4 | 3/4 | 4/4 |
| Repeated sends with second draft recovered | untested | 6/12 | 12/12 |

The previous and revised apps sent the right message in all 12 timing runs each. The previous Sol build could not recover the newer draft. The revision asks for the latest unsent text to be stored by room ID and tested after closing every tab. Guidance grew from 1,303 to 1,405 characters. Input counts in checks.csv include CLI context.

One synthetic brief, one new generation each for gpt-6.2-astra and gpt-6.1-sol via automatic inline guidance. The earlier builds are historical. This is targeted retesting. Repeated gestures on the same files do not measure generation reliability. No separate design skill or human preference scores. Timing runs use 0, 125 and 250 ms twice per app. The restart test transfers only local storage into a fresh browser context. No physical device or crash recovery tests.

Edge checked both galleries at 390 and 1280 CSS pixels across nine modes, two models and both sides for 144 panel checks. A separate temporary database verified submission, edits, retry and new ballots. Both revised builds passed the editing, composition, accessibility smoke, reconnect and reload probes. The candidate passed 94 unit tests, 334 historical routing checks and 13 positive and four negative installation checks. No live installation. Scripts require sibling studies. See checks.csv and timing.csv for individual results.
