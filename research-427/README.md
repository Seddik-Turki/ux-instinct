# Folio · pop-up book studio

[Open the four blind comparisons](http://127.0.0.1:48731/427/Review). Choose a design before opening the task or reading the results. Use Full screen A or B for the same live app and Escape to return. New tab opens a fresh isolated copy. Submit votes saves on this computer. The keyboard shortcut is Ctrl+Enter from the comparison page.

## Try it

- Click the illustration of a hinged flap. Tap an arrow key, hold it, then undo twice. Slowly drag the illustration with Shift held. Try both vertical and horizontal movement and a path across the hinge.
- Save an edition. Change both texts, move the flaps, send a message and begin another. Restore the earlier edition. Type a word, undo twice and redo twice. Check both pieces of writing, the thread and the pose.
- Send a message. Paste a different draft. Undo twice, then Redo. Check whether the draft or the sent text returns. Use Replay tests to see saved browser states. Missing steps are labeled.

## Study design

Eight fresh generations on a new synthetic book studio brief. Two per model per condition with GPT-6.3 Astra and GPT-6.2 Sol. No extra design skill or rerolls. The control received only the brief. The assisted condition received the 1,341-character 2.18.12 output selected by the inline hook on that brief. It contains no named app or target labels. The app request specified the product capabilities and localStorage. It left out keyboard, interruption and fine-adjustment behavior. The prompt, archive and runner fingerprints were frozen before generation. The test harness runs the automatic prompt hook and appends its output. This measures inline guidance, not whether a model would discover an installed skill without the hook.

The native browser checks ran in offline Edge with synthetic data. Local storage recovery does not simulate a real server. The interactive previews use a sandbox with per-side simulated storage. Compare aesthetics directly. The automated fit checks cannot establish a design winner.

## Scoring details

The original Shift test followed the horizontal path in protocol.md at each calibrated grip. Vertical motion was added for every build after a vertical implementation surfaced. Both directions are preserved in the gallery. The supplementary test in projected.py estimates each flap's preferred direction from the signed responses to the two paths. It tests a fresh 40-pixel sweep in both directions along that vector. Compare the observed angle with 0.25° per pixel at each step. An exploratory tolerance of 0.65° accommodates whole-degree rounding. Also check the other flap and Escape with a late release. The projected test is a follow-up, not a preregistered outcome.

Click and Enter on reopened drafts were added as independent trials after a duplicate SVG identifier disabled a button. For the remaining messaging sequences, a disabled button in those builds was bypassed using the app's own Enter shortcut. A missing draft counts as incomplete in end-to-end results. An inaccessible edition list counts as incomplete and subsequent unavailable steps have no invented captures. Voting data stays separate.


## Results

| Observed behavior | Without | With 2.18.12 |
|---|---:|---:|
| Independent drag and camera orbit | 4/4 | 4/4 |
| Undo and Redo both drags while preserving text | 0/4 | 4/4 |
| Arrow tap, hold, separate Undo and Redo | 0/4 | 4/4 |
| Cancel through Escape and tab switch, late release and reload | 0/4 | 4/4 |
| Undo only the focused text and Redo | 0/4 | 4/4 |
| Switch spreads and reopen with text and draft intact | 3/4 | 4/4 |
| Send once, close offline, recover and send another draft | 3/4 | 4/4 |
| Click Send after reopening untouched draft | 1/4 | 4/4 |
| Enter sends after reopening untouched draft | 2/4 | 4/4 |
| After Send, Undo twice then a single Redo recovers the new draft | 0/4 | 3/4 |
| Recover edition and keep chat and pose on reopening | 2/4 | 4/4 |
| Undo and Redo the restoration from either writing field | 0/4 | 4/4 |
| Type after restore, Undo twice, Redo twice | 0/4 | 4/4 |

Both unassisted Astra samples left Send disabled. The button and its SVG symbol shared an ID. Enter still worked. In one of these apps the same error left History inaccessible. One Sol control dropped the draft on reopening, leaving nothing to send. The other used Enter for a newline. This is a reasonable multiline convention. The Send column and Enter column measure different things.

All four controls returned the already-sent text twice in the composer during the single-insertion test. There was no second post. One assisted Sol sample required an extra Redo after a second Undo at an empty draft. A separate follow-up varied the number of Undos from one through three. One Undo took one Redo to recover the draft. Two or three Undos required two Redos. See redo-followup.json. No score was changed by the follow-up.

For Shift-drag, none of the four assisted builds mapped horizontal movement alone to four pixels per degree on both flaps. Three used vertical motion. One followed the projected normal to each hinge. The supplemental projected test found all eight assisted flaps followed the expected gain with at most 0.5° error, reached all 20 nearby angles and canceled correctly. None of the eight control flaps met this combination. Some controls already reached all nearby degrees by ordinary dragging. This is a test of precision mode, not evidence that users prefer the slower motion.

All eight layouts had zero horizontal page overflow at 1280, 720, 680, 390 and 320 CSS pixels. Some flaps appear almost edge-on at startup. Check the apparent size of the draggable surface and whether the generated controls distract from the book. There are no inferred design votes.

### Cost and limits

The four control generations used 73,112 input and 85,388 output tokens. The four assisted generations used 74,328 input and 120,305 output tokens. The mean input difference was 304 tokens. Output increased by about 41%. Both totals include the hosted environment. One brief with two repeats per model provides directional evidence only.

See combined.csv, audit.csv, precision.csv, boundary.csv, extra.csv and sent.csv. Each row in combined.csv uses fine for the exploratory horizontal-or-vertical criterion only. The projected measurements are in checks/*.projected*.json. The supplementary probes and changes to the measurement method were made after the prompt and generations were frozen. None edited the scored HTML.
Verification covered 1,856 replay positions across two viewport widths. Each width included 910 captured images and 18 explicit unavailable steps after the broken History button. All eight sides passed standalone tab and fullscreen tests including edited text and pose retention. Ballot tests used a temporary database. See verified.json and verify.py.
