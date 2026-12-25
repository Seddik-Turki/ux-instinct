# Pinwheel · Keyboard, camera and draft recovery

[Open the four blind pairs](http://127.0.0.1:48731/347/Review) · [Previous pairs](http://127.0.0.1:48731/343/Review) · [Native results](audit.csv) · [Next candidate](../research-349/README.md)

Full screen A or B keeps the working session. Escape exits. New tab opens a fresh standalone view. Choose Replay tests for stills and measured values. Submit votes records preferences locally. Judge appearance separately. No visual preference follows from these checks.

## Method

Four new assisted builds with the frozen 2.17.86 inline hook. Two repetitions on GPT-6.2 Sol and two on GPT-6.3 Astra. Identical synthetic product brief without interaction hints. The runner invoked the actual hook and appended its response. No design companion or quality retries. The four original controls from 341 are byte-identical. This is an iterative development comparison with shared controls. Each column has four runs including unavailable viewers. The earlier builds used 2.17.84. Additional retrospective probes on those builds are in [348](../research-348/README.md).

| Observed outcome | Alone | 2.17.84 | 2.17.86 |
|---|---:|---:|---:|
| Starts and tracks a 384° sweep | 3 | 3 | 4 |
| Escape survives late release and reload | 0 | 3 | 4 |
| Undo and redo a committed rotation | 1 | 3 | 4 |
| Small step after resize | 0 | 3 | 4 |
| Five arrow presses from a held key undo as one edit and redo | 0 | 3 | 4 |
| Brief undo and redo leave chat alone | 0 | 4 | 1 |
| Unsent chat returns after reopening | 0 | 4 | 4 |
| Brief returns after reopening | 3 | 4 | 3 |
| Send, undo in empty chat, undo and redo a later draft, undo brief only | 0 | 4 | 1 |

Both new Sol builds used WebGL and worked. The Astra builds used other rendering paths. This sample cannot establish a reliable startup rate. All working viewers took small arrow steps. We pressed ArrowRight down five times before a single release. The chat caret test inserted a letter one place before the end without rotating anything. All working viewers passed that check. The controls rotated 6°, 25° and 32° in response to a two-pixel movement after resize. The new changes were 0–1°. The small-step threshold from 343 is 3° with at most 1° additional on release.

After orbiting, a 43 px right and 26 px upward drag followed by a return to the grip restored the original angle on all seven working viewers. Outward angles were 15–92° alone and 23–63° assisted. A separate change of elevation and re-grip on one control produced 92°, 41°, 14° and 4° with the same displacement. Projection and grip matter. Sensitivity is left to human judgment. The geometry detector uses blue pixels and the displayed angles. A transient duplicate angle on one viewer is excluded by reading the final three labels.

All four assisted runs accepted Enter and three accepted the button. All four kept sent text out of empty chat keyboard history and let me undo and redo the next draft. Only one also protected the brief throughout and restored it independently. That build used separate editing documents. The same aggregate held with browser document commands. All controls accepted both sending paths. Mean output rose from 13,181 to 18,748 tokens. Five width probes found no outer layout collisions or horizontal overflow. They cannot establish visual quality or rule out clipping inside editors.

## Verification

Run audit.py --live using offline Playwright and Pillow with Edge. It checks the freeze, control hashes, raw traces, 464 replay comparisons, eight standalone editing checks and four fullscreen checks. steps_test.py exercises 29 replay steps per side per pair at 390 and 1280. live_tab.py edits and sends from every standalone tab at desktop width. The hub fullscreen_test.py checks fullscreen and the adjacent new tab at both widths. Browser tests use isolated contexts. Native probes ran on the original standalone apps. The sandbox adapter relays one build's two editors through source-checked messages. Focus, height and composition can differ from the native captures. The safety wrapper recognizes two exact empty editor frames and a local WebGL attribute variable named location. No generated source was changed for scoring. Earlier failed instrument captures were retained separately where applicable.
