# Checking apparent text collisions

The layout scan flags intersections between DOM text rectangles. Large fonts and tight leading can trigger it even when the letters do not touch. This experiment uses Edge custom highlights on a disposable page to change one text range from black to white while making the other transparent. It repeats black to reject unstable images. It compares the two glyph masks, counting shared pixels above a luminance difference threshold of 47. The source apps are unchanged.

Two controlled pages calibrate the check. Identically positioned text gave 2,231 shared pixels. The same text separated by 44 px gave zero despite intersecting layout boxes. Fourteen of 16 flagged pairs across six Airshift screenshots yielded stable measurements, all zero. Two were inconclusive and remain null. These results refine the visual warning in study 170. At 600, 900 and 1280 px the large stacked cover lettering did not show shared letter pixels. At 390 px one pair remains unresolved.

A zero count does not establish readability or detect concealed controls, same-node line collisions, clipping, low contrast or text baked into images. Inspect the original screenshots. Use the same workspace and run uv run --offline --with playwright --with pillow python glyph.py 170. The script skips existing results.
