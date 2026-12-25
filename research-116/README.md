# Keyboard movement follow-up

These are exploratory probes of the unmodified Soundcheck 2.17.15 and Bayline 2.17.16 comparisons. The 2.17.18 candidate adds a held-key rule in response. The candidate has passed routing and packaging checks only. These figures do not measure how models implement the new rule.

| Study | Arm | Hold moves | Whole undo | Partial undo | Two taps undo separately | Direction | Return |
|---|---|---|---|---|---|---|---|
| 113 | control | 4/4 | 0/4 | 0/4 | 0/4 | 4/4 | 4/4 |
| 113 | nudge | 4/4 | 0/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| 114 | control | 4/4 | 0/4 | 0/4 | 0/4 | 4/4 | 4/4 |
| 114 | nudge | 4/4 | 0/4 | 4/4 | 4/4 | 4/4 | 4/4 |

Control is the baseline. Nudge is the skill. After list selection, repeat Right six times without releasing, then release, undo once, redo once and try two separate Left taps. A whole undo returns the object to its starting coordinates. Partial undo changes its coordinates without returning it to the start. The perspective test uses four taps per direction. Movement is measured by the median blue pixel in the canvas, a proxy for the object center. Direction requires movement of the selected item only and more than one pixel along each intended axis. Drift is perpendicular pixel movement divided by movement along the intended axis. It can be affected by camera angle, lighting and occlusion.

The scripts use the sibling studies in the original workspace. No generated apps, live settings or submissions were changed.