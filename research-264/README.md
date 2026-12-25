# Loft, round 264

[Four blind comparisons and replays](http://127.0.0.1:48731/264/Review). Two runs per arm on GPT-6.2 Sol and GPT-6.3 Astra, one synthetic brief, reversed order. No design companion. Frozen 2.17.61 activated automatically in 4/4 assisted builds, with a 1,233-character cue. See protocol.md, freeze.json, usage.csv and results.csv. Median uncached input was 9,616.5 vs 6,855 tokens. Median output was 15,666.5 vs 12,421.

| Behavior | Without | With |
|---|---:|---:|
| Tab to chair, Right moves only chair | 2/4 | 4/4 |
| Same with Undo and Redo | 0/4 | 4/4 |
| Click inventory, Right and history | 1/4 | 4/4 |
| Click canvas, Right and history | 1/4 | 3/4 |
| Two page shifts, stable within 0.15 m | 0/4 | 3/4 |
| Title caret edits | 4/4 | 4/4 |
| Camera button Right moves furniture undesirably | 1/4 | 1/4 |

The second assisted Astra output failed shader compilation. Its list remained interactive. Count its canvas attempts as failures, never a stable drag or intentional cancellation. The other seven acquired the chair. Every control drifted after two shifts. See continuity.json. No flagged text collisions across the measured DOM and 2D canvas samples. These checks miss WebGL text, some occlusion and most visual preferences. Camera and double shift probes are exploratory. No design votes inferred. The sample cannot establish broad model differences.

Use scout.py and layout.py then exercise.py, shift.py, labels.py, double.py, resume.py, camera_focus.py, report.py, shift_report.py, audit.py and costs.py on existing outputs. No regeneration needed. Initial coordinate selector errors are retained as .initial. The reviewed shader input declarations in frames.py are restored verbatim. Rebuild Review.html with compare.py. verify.py checked 848 replay rows. live.py checked all 16 pane and width combinations. ballot_test.py exercised a disposable database. Local repairs in 267 and 268 do not affect results.
