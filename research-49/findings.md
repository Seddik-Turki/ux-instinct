# What changed in Liner

| Required task | General | 2.13.2 | 2.13.7 |
|---|---:|---:|---:|
| Accept, undo and redo the decision and text | 0/4 | 0/4 | 4/4 |
| Recover from a failed write | 4/4 | 4/4 | 4/4 |
| Read edits to opposite ends after closing both tabs | 0/4 | 4/4 | 4/4 |
| Total | 4/12 | 8/12 | 12/12 |
| Separate same-phrase check, by input order | 0/8 | 4/8 | 5/8 |

General and 2.13.2 scores come from Round 43. Four fresh candidate revisions share one draft and brief, with two generations per model. The replay targets a known weakness. The skill changed both routing and wording. The result gives us a reason to carry forward the undo guidance and test a fresh editor.

## The difficult case

Both Astra revisions exposed both versions in both orders and preserved the primary essay. One Sol revision did this once and retained only one marker in the opposite order. The other stored both but offered no visible way to open the other version after reopening. This distinction matters when deciding what to teach the agent. Ask it to verify that the user can find and read each saved version after a cold start.

The original 2.13.2 Sol revisions silently changed the primary text after viewing a copy in four of four cases. No such change was observed with the candidate. Three candidate cases lacked access to both edits, so only five successful previews demonstrate preservation. Inputs preceded the first write in all eight guided cases. General revisions wrote immediately, so the timing of their saves differs.

## Measurement notes

The unchanged browser probes read the active text editor. A follow-up used the version selector for Astra 1 in the opposite-end task. The same-phrase check also reads the explicit preview dialogs for Sol 1 and Astra 2. Original observations remain in the preselect and pre-dialog files. The gallery checks activate preview controls by keyboard. A simulated phone pointer click on Saved copies did not reliably open its dialog in the frame. Treat touch usability as unverified.

The candidate changed fewer screenshot pixels than the general revision in all eight draft comparisons. Median change was 0.41% versus 16.97%. Only the separate human design ballot can tell us about preference. Mean input token counts including shared setup were 22,427 guided and 22,416 general. Mean output counts were 5,032 and 4,164.

See outcomes.csv for primary tasks, same-phrase.csv for the supplementary originals and repeats.csv for fresh browser runs on the same four generated files.

## Reliability

Three more runs in each order per candidate produced 16 successful recoveries in 24 attempts. Astra passed 12/12. Sol 1 passed 4/6 and lost a marker twice. Sol 2 stored both markers 6/6, yet exposed both 0/6. All 24 had overlapping inputs. These repetitions measure the same four implementations. They do not expand the model sample.
