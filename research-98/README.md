# Soundcheck · Study 98

[No skill vs revised](http://127.0.0.1:48731/98/Review) · [Frozen vs revised](http://127.0.0.1:48731/98/Revision) · [No skill vs frozen](http://127.0.0.1:48731/98/Frozen)

Rate the design before opening the task. The galleries share outputs, so finish voting before revealing sides. Try a move, start a second drag, hit Escape and release. Undo and redo the first move. Switch views, edit the show name and try undo there too. The optional controls let you simulate focus loss or release capture during a drag. Use Submit votes on the site. The standalone pages keep browser ballots and a CSV backup.

## Results

| Passed | No skill | Frozen 2.17.6 | Revised |
|---|---|---|---|
| Move just the drum kit in perspective | 4/4 | 4/4 | 4/4 |
| One-step keyboard undo and redo | 0/4 | 0/4 | 4/4 |
| Escape restores the start position | 0/4 | 0/4 | 4/4 |
| Cancel preserves pending redo | 0/4 | 0/4 | 4/4 |
| Simulated window blur restores position | 0/4 | 0/4 | 4/4 |
| Simulated touch cancel restores position | 0/4 | 0/4 | 4/4 |
| Camera change preserves coordinates | 4/4 | 4/4 | 4/4 |
| Undo and redo still work after switching cameras | 0/4 | 0/4 | 4/4 |
| Top-view drag and tested bounds | 4/4 | 4/4 | 4/4 |
| Native undo and redo in show name | 4/4 | 4/4 | 4/4 |

Two generations per condition per model, gpt-6.2-astra and gpt-6.1-sol. One new synthetic prompt. The original selector recognized media only. It missed dragging an instrument around a stage floor. All four frozen builds attempted detailed lookups that failed and received a short fallback. The separately frozen follow-up recognized object manipulation from the movement and surface, using the existing inline 3D reminder. The difference includes both routing and delivery. Only the initial comparison was held out. More varied applications are needed before generalizing. No design skill, manual app edits or inferred human preferences.

Reported input totals including CLI context were 74,478 control, 189,260 frozen and 74,994 revised. Detailed tool attempts and context sizes affect these totals. They are not estimates of per-prompt skill cost.

## Scope and limitations

The tests read displayed X and Z values in Edge. Each cancellation starts after a measured position change. Redo preservation requires a working undo stack. The camera test compares canvas images and coordinates. Bounds check one outward drag of the instrument centre. It does not establish footprint collision prevention or precise projection. For the second frozen Sol top view, the drumheads hid the blue sides. The color locator missed the kit. A screenshot supplied the centre for the repeated measurement on the same file. Focus loss is simulated. Touch uses browser emulation. No physical device testing.

The three galleries loaded at 390 and 1280 CSS pixels. All canvases were present and the first pair in each gallery exercised simulated focus loss. Temporary ballot tests verified partial votes, updates, submission failure and retry without altering the live database. All standalone pages fit the tested widths. In the second revised Sol phone capture, the rear stage label crosses the drum kit and audience and dimension labels overlap. Review visual quality separately.

## Candidate

The optional archive changes the English selector and reuses existing guidance. It passed 91 unit tests, 334 historical checks, 13 isolated installation briefs and four exclusions. The frozen follow-up identified 24/25 targeted cases. The package additionally filters slider plurals and other interface nouns, passing all 25 while reproducing the exact Soundcheck hint. The 25 are tuning cases. The counts can overlap. Nothing was installed live. Scripts depend on sibling study folders. Galleries are standalone.
