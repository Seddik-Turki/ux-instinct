# Soundcheck 113

Try Review.html before looking at results.csv or the filenames in outputs. Submit requires the local review hub at http://127.0.0.1:48731/113/Review. Each browser assigns its own sides.

Astra 6.3 and Sol 6.2 at medium reasoning. Two independent runs per arm and model, no extra design skill. Compare no skill to a frozen inline candidate with list navigation, cursor feedback and text clearance. Prompt unchanged from study 98 and free of shortcut or layout instructions. No app edits or quality retries. Score keyboard moves by list click and Tab separately, arrow direction in top view, focus and one-step history. Test drag, cancellation, interrupted and repeat moves. Inspect 390 phone, 600 split pane and 1280 desktop text bounds including canvas labels and check visible captures. Historical builds excluded from scores.

## Results in Edge

| Passed | Without | With |
|---|---:|---:|
| List → Right | 4/4 | 4/4 |
| Tab → Right | 2/4 | 4/4 |
| Tab → Enter → Right | 4/4 | 4/4 |
| Canvas → Right | 4/4 | 4/4 |
| List nudge undo and redo | 0/4 | 4/4 |
| Keep list focus | 3/4 | 4/4 |
| Top ↑ then ↓ | 4/4 | 4/4 |
| Grab cursor | 4/4 | 4/4 |
| Drag | 4/4 | 4/4 |
| Drag undo and redo | 0/4 | 4/4 |
| Escape | 2/4 | 4/4 |
| Capture loss rollback | 0/4 | 4/4 |
| Simulated blur rollback | 0/4 | 4/4 |
| Touch cancel rollback | 1/4 | 4/4 |
| Two release orders with history | 0/4 | 4/4 |
| Native show name history | 4/4 | 4/4 |
| Camera independence | 0/4 | 4/4 |
| Stage limits | 4/4 | 4/4 |

Both Astra baselines needed Enter after tabbing to the drum row. Both Sol baselines moved immediately. Every build moved after clicking the row. All 16 live panels (desktop Both and phone Solo) repeated the click and Right test without horizontal overflow. The clearest difference was recovery after movement. The tests checked displayed coordinates and the direction of the blue pixels for Top view.

## Text review

Across 48 initial layouts (three widths, two views, eight apps), the detector found no horizontal page overflow or out-of-bounds text. Its warnings included visually hidden labels and adjacent desktop title line boxes with clear visible separation. One baseline heading had tight letter spacing. The detector estimates ink and cannot establish readability. An exploratory 600 px test also moved drums onto the keyboard with arrows. See *.cluster.jpg for the resulting labels. The instruments themselves can obscure one another.

## Limits

One repeated prompt, four matched pairs. Scores measure behavior, not visual preference or other apps. No new human votes are included. The skill's automatic hook output was computed locally and supplied inline to hosted runs. This does not test model discovery. No additional design skill. The package is a candidate with isolated installation checks, no change to live settings. Study scripts depend on sibling research utilities in the original workspace. The gallery embeds the builds with interruption controls. Raw measurements and screenshots support offline review. Initial failed row locator for a numeric prefix retained as .initialNavigation, then remeasured with the corrected locator. No build replaced.
