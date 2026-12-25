# Switchyard · 3D skatepark planner

[Compare four pairs](http://127.0.0.1:48731/253/Review) · [Follow-up on layout shifts](http://127.0.0.1:48731/254/Review) · [Results](results.csv) · [Token usage](usage.csv)

Eight fresh standalone apps from one synthetic prompt with no UX requirements. Two generations per arm each on Astra 6.3 and Sol 6.2. The frozen 2.17.57 automatic hook produced 1,246 characters. The harness appended that text on the assisted side. The optional reference was not explicitly sent. No companion design skill. All eight outputs ran. Rate aesthetics separately. A single new prompt in a familiar family cannot establish general model superiority.

| Browser action | Without | With |
|---|---:|---:|
| Click pyramid and press Right | 4/4 | 4/4 |
| Choose from list and press Right | 3/4 | 4/4 |
| Move, Undo and Redo from both starting points | 0/4 | 4/4 |
| Edit name with native caret movement | 4/4 | 4/4 |
| Large displacement on narrowing during drag | 4/4 | 0/4 |
| Cancelled on resize | 0/4 | 4/4 |

The controls jumped 3.48 to 5.90 m. Every assisted build cancelled the gesture and restored the initial pose. That avoids committing a jump but loses the preview. A follow-up on those four builds verified that Redo survived cancellation and the next drag could be undone and redone. No build continued the drag smoothly through resize.

No overlap warnings remained in 56 HTML width checks or 96 canvas observations. The canvas test checks text bounds and clipping, with no guarantee of full visual legibility or collision coverage. The first Sol measurement double-counted a label redrawn after a full repaint. Its screenshots are in first-labels. The updated probe clears earlier bounds when the whole canvas is painted. One parser setup failure from capitalization in obstacle names was corrected and the initial attempts archived. The preview guard recognizes an exact loop comparing an index with objects.length that resembled an embedded object tag.

Median uncached input was 7,534 vs 10,812 tokens. Median output was 12,543 vs 15,135. Both assisted Astra generations recorded two failed command attempts. Their returned HTML was retained. This small sample does not isolate prompt cost.

To verify existing files run scout.py, layout.py, exercise.py, labels.py, resume.py, report.py and costs.py. compare.py assembles the review. verify.py checked 352 table rows and 160 images, and ballot_test.py used disposable data. The original source, prompt, order and frozen route are hash checked. Keep the existing outputs when reproducing the analysis.
