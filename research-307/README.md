# Canopy · screen direction and recovery

[Four blind pairs](http://127.0.0.1:48731/307/Review) · [Follow-up](http://127.0.0.1:48731/310/Review) · [Scores](scores.csv) · [Generation usage](usage.csv)

Try Full screen on either side. In the app, select Iris, tap Right, orbit or switch to Back, then repeat. Return to the comparison and open the task for step-by-step replay of the recorded keyboard and drag trials. The size selector resizes the live app. Target check uses original captures.

Eight new apps on one synthetic pavilion brief. Two runs per condition per model on GPT-6.2 Sol and GPT-6.3 Astra. No design companion. The harness appended the exact automatic 2.17.71 response. It matched a 3D planner but did not recognize the inventory wording. This missed the specific arrow and short landscape cue. No prompt corrections or quality retries.

| Endpoint | Control | 2.17.71 |
|---|---:|---:|
| Center visible and Right moved Iris alone | 25/28 | 28/28 |
| Inventory click moved Iris with Right | 3/4 | 4/4 |
| Inventory click, Right, undo and redo | 0/4 | 4/4 |
| Hold, separate tap and two undo/redo steps | 0/4 | 4/4 |
| Lost focus during hold, followed by tap and undo/redo | 0/4 | 4/4 |
| Hold then lose focus and reload | 0/4 | 4/4 |
| Keep last drop and discard uncommitted drag on reload | 0/4 | 4/4 |
| Title selection and undo/redo | 4/4 | 4/4 |
| Screen-right after four taps across camera presets | 7/16 | 7/16 |

The last endpoint is exploratory. It tracks a connected blue patch before and after four taps. Screen-right requires only Iris to change, more than two pixels of positive horizontal movement and less vertical movement. One build per arm moved screen-right in all views. Each of the other three reversed direction in Back view. Fixed world axes can be intentional. The brief did not specify this convention. Repeated views and sizes are not independent apps.

The three center misses all came from the same Astra control in short landscape views with no detected blue target. Text range checks found no intersections. The separate study 313 checks clipping. The median uncached input was 7,010.5 tokens in controls and 4,263 with the skill. Median output was 13,733.5 and 16,509 respectively. Caching and agent tool use vary.

Use scores.py and report.py to recompute from saved evidence. For fresh measurement in a separate copy, run scout.py, component.py, bench.py and camera.py under Playwright with Edge and Pillow. compare.py builds Review.html. Verify using verify.py, visual_test.py, toolbar.py 307/Review and ballot_test.py. Gallery checks passed 720 replay rows and 112 original target views, keyboard focus, submission, retry and reset. QA used a disposable inbox.
