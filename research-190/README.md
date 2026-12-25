# Limelight · Arrow direction and keyboard access

[Without vs revised](http://127.0.0.1:48731/190/Review) · [Earlier vs revised](http://127.0.0.1:48731/190/Revision)

Tested all twelve original stage planners from 181 on desktop in Edge. Select the blue piano. Tap each arrow four times and reverse it with four opposite taps. Verify that only the piano moves, the dominant direction matches the arrow and the world coordinates return to the starting point. Repeat after clicking the overhead camera control. In a separate fresh tab use Tab only to reach the piano. Activate with Enter and tap Right. Check focus, Undo and Redo.

| Interaction | Without | 2.17.35 | 2.17.37 |
|---|---:|---:|---:|
| All four directions and returns from audience | 4/4 | 4/4 | 4/4 |
| View change detected | 4/4 | 4/4 | 3/4 |
| Overhead change then all directions and returns | 4/4 | 4/4 | 3/4 |
| Piano reachable with Tab | 4/4 | 4/4 | 4/4 |
| Tab, Enter, Right and focus retained | 3/4 | 4/4 | 4/4 |
| Same sequence followed by Undo and Redo | 0/4 | 4/4 | 4/4 |

The blue pixel median is estimated from a two-pixel grid over the canvas. The expected axis must dominate and move at least four pixels. The return allows three pixels of variation. This is an approximate measurement for these scenes, where the piano is the dominant blue object. A changed image after a camera click is a proxy for switching views. One button with an ID shared by its SVG symbol did not switch. No overhead conclusion can be drawn for that app. One control moved correctly but lost focus on the prop button.

The two comparisons have 576 checked replay rows and 32 live panels. The recorded screen deltas come from standalone apps at desktop size, independent of preview size. Two builds per model and condition, all historical. Keep neighboring folders available for reproduction.
