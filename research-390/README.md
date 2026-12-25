# Canopy · targeted follow-up

[Compare the four pairs](http://127.0.0.1:48731/390/Review) · [Original comparison](http://127.0.0.1:48731/388/Review) · [Methods](methods.md) · [Results](report.csv) · [Usage](usage.csv)

The original 2.17.97 hook missed the specific 3D editing path on this brief. The revised 2.17.98 hook automatically delivered 1,291 characters of checks. The synthetic user request stayed identical. Four fresh assisted apps were generated in two repetitions each on GPT-6.3 Astra and GPT-6.2 Sol. Controls and their evidence were copied byte-for-byte from 388 after verifying the prompt and output hashes. Across the two rounds there are 12 unique apps. This comparison measures a targeted repair on a known brief, with all the variability of sampling another output. It cannot establish performance on new apps. The design vote remains open.

## Results

| Observed behavior | Controls | Revised |
|---|---:|---:|
| Immediate Undo and Redo inside planting field | 4/4 | 4/4 |
| Undo plan edit after chat and redo without changing chat | 0/4 | 4/4 |
| Recover complete draft after tab close | 0/4 | 4/4 |
| Keep plan after tab close | 4/4 | 4/4 |
| Send once, leave composer clear after Undo and reload | 4/4 | 4/4 |
| Hold Right Arrow, undo all five steps and redo | 0/4 | 4/4 |
| Two taps undo separately | 0/4 | 4/4 |
| Empty scene Undo and Redo preserve both texts | 3/4 | 4/4 |
| Drag the visible rail | 4/4 | 4/4 |
| Escape cancels through late movement, release and reload | 0/4 | 4/4 |
| Undo and Redo a committed drag | 0/4 | 4/4 |

The Send test retyped missing drafts for controls. One control's planting field was reopened after explicit Save. See the original report for caveats. Per-app tests are correlated.

Mean reported input increased by 277 tokens from 18,258 to 18,535. Mean output increased from 17,430 to 22,659, about 30 percent. These are full CLI turn counts, including host context and reasoning where reported. They are neither a tokenizer estimate of the guidance nor a billing calculation.

## Rendering defect

One Sol build had two global functions named post. Messaging replaced the helper that drew the greenhouse pillars. The unmodified app remains in the gallery and the results. A local experiment in posts.py renamed only the drawing function and its callers, restoring the missing pillars without affecting draft recovery or sending. The visual defect illustrates why interaction pass counts alone cannot decide design quality.

See protocol.md and methods.md. Generation is complete. The follow-up candidate in 391 has no hosted evidence here.

QA verified 720 replay images and captions across two widths, all eight fullscreen views and independent tabs, phone and desktop entry points, and isolated ballot save, update, retry and persistence. The verified diagnostic rendering is in post-test/verified.jpg. The replay retains the original missing supports.
