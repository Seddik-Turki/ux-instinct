# Flytower interruption replay

[Open all four blind pairs](http://127.0.0.1:48731/338/Review) · [Scores](results.csv) · [Original builds](../research-337/README.md)

Use **Replay tests** to compare six recorded steps with the arrow keys. The caption reports both text values even when a panel hides one. Screenshots and scores use native builds from 337 with the 2.17.81 hook. The interactive previews retain 337's isolated frame adapters and independent tab behavior. No new generations. These are new observations on the same four pairs, so do not pool votes with 337 as independent evidence.

## What failed

After a verified drag, the test held the pointer down, pressed Tab toward a textarea, pressed Escape, moved another 28 px horizontally and released. All four assisted builds restored the column by the end of the Tab sequence. None of the controls did so before Escape. After release and reload, one control and all four assisted builds had the original pose. The actual target matters. Forward Tab reached a textarea in two controls and three assisted builds. In that subset, both controls committed the unwanted movement and all three assisted builds restored the original pose. The remaining runs reached the document body. A separate reverse traversal in the first block is archived under reverse.drag.json. One assisted app had writing on a separate page. We did not count that traversal as entering text.

| Test in a fresh context | Control | Assisted |
|---|---:|---:|
| Direct script undo | 4/4 | 4/4 |
| Switch to chat without typing and return, then undo | 4/4 | 4/4 |
| Type in both, undo only the script with Ctrl+Z | 1/4 | 3/4 |
| Same with document.execCommand('undo') | 0/4 | 3/4 |
| Undo and redo the script without losing chat | 1/4 | 3/4 |

One control undid the chat draft when focus was on the script. Two other controls and one assisted app left both values unchanged. The separate command probe exercises browser editing history via the document API. It does not test the OS menu. The first editable field in one editor is the title. Results concern Edge on this machine. All scenarios used fresh synthetic data. The design votes remain independent.

## Reproduction

Run interrupt.py, reverse.py show1, cause.py, check.py and audit.py from this directory in the same offline Playwright environment as 337. Existing results are skipped. Source digests are verified against the generated HTML. make.py assembles the gallery scripts, compare.py builds the review before first service. steps_test.py verified image bytes and captions 96 times across both sides and widths. live_tab.py verified eight independent tabs with editing and sending. The full screen test checked A and B at 390 and 1280 pixels. The ballot test passed partial submit, update, persistence, retry and new ballot checks.

Routing exercises use reach.py, holdout.py and fresh.py with a package directory number. Classification checks for both the screen axes and remote Send guidance markers. It measures routing, not implementation. See 339 and 340.
