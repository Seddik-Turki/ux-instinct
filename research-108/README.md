# Cuehouse · Protecting a draft during Send

[No skill vs revised](http://127.0.0.1:48731/108/Review) · [2.17.11 vs revised](http://127.0.0.1:48731/108/Revision) · [No skill vs 2.17.11](http://127.0.0.1:48731/108/Original)

Rate design first. Choose While Send is held. Select Next step on each side to see the recorded first tab before pressing Send, when a second tab edits the draft, after releasing and after reopening. The live demo underneath starts from the last state. Compare the transcript and the composer separately. Submit votes on the site. Standalone copies keep independent browser ballots.

## Findings

| Check | 2.17.11 | 2.17.12 |
|---|---|---|
| Correct send with newer draft recovered | 12/12 | 12/12 |
| Original draft stayed visible during a storage event while holding Send | 2/2 | 2/2 |
| Correct message and draft after the interruption | 2/2 | 2/2 |
| Restored and previous versions visible in full after reopening | 2/2 | 2/2 |
| One-step undo and redo of restore | 2/2 | 2/2 |

The earlier short experiment's Sol failure did not recur with either exact package. No measured advantage on this prompt. The revised guidance explicitly protects nonempty drafts from storage events and uses 1,439 characters versus 1,445. The historical plain apps kept the text stable during the press. One lost the newer draft on reopen, the other lost the outgoing message. The revised Astra history offered an older saved rehearsal rather than the precise initial live note. The test picked that older snapshot. Both texts were then checked in full.

One fresh generation per arm on gpt-6.2-astra and gpt-6.1-sol, with the same synthetic study brief. The first Sol 2.17.11 process timed out at 380 seconds with no output. It completed on one transport retry with a longer timeout. No quality retries or manual edits. One unsuccessful tool call in Astra 2.17.11. The inline hook had supplied the guidance. No separate design skill or user preference inference. Control files come from earlier studies. Press trials use 0, 125 and 250 ms twice each on the same build. They measure interaction consistency within an app. The separate interruption test requires an actual storage event before release. See evidence and results.csv. Blank cells indicate unmeasured cases.

Three galleries were checked at 390 and 1280 CSS pixels across five modes for 120 panel states, including the four-step replay and history previews. Submission and retry checks used temporary ballots. The revised candidate passed 100 unit tests, 334 historical routing checks, 32 previously tuned wording cases and 13 positive and four negative installation cases. One exact-text fixture was updated. No live installation.

Scripts use sibling study folders, Edge and Playwright. The review hub supplies submission. No actual votes are included.
