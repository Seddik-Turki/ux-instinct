# Leafpress keyboard and visual review

[Open four blind pairs](http://127.0.0.1:48731/512/Review). Choose Landscape and toggle **After arrow key**. Compare the focused control with the jacket it changes. Toggle back to compare opening compositions. Phone, Small and Desktop cover the other sizes. Try live apps starts from the original state. Full screen retains current work, New tab launches a fresh copy and Submit records the review locally.

The apps are from 488 via 491, two runs per model of Sol 6.2 and Astra 6.3. Each pair compares the original plain app and the 2.18.28 automatic hook from that run. Sides are randomized. Earlier exposure can affect recognition. These are repeated observations of the same eight apps.

## Keyboard and visual findings

audit.py used Edge at 320 × 640, 390 × 844, 680 × 360 and 1280 × 860. Tab from the opening view reached each flap range. ArrowRight increased the targeted value alone and ArrowLeft restored the two starting numbers. All 32 checks per condition retained focus and passed five hit points along the slider before and after the increase. One plain Astra app overflowed horizontally by 5 px at 320. The measurements cover values, focus and pointer visibility. They cannot confirm the rendered geometry changed or rank visual preference.

I inspected all eight 680 × 360 leftView images in frames. Only show1-sol-control kept the whole jacket visible. The other seven cropped the top of the jacket, ranging from partial crops to a thin strip. This observation covers the left control after keyboard navigation in these specific views. It is sensitive to browser scroll behavior. Compare captures before attributing an issue to layout or focus scrolling. The counts are too small to generalize.

score.py verifies the source and focus capture hashes and writes score.csv. Gallery QA verified all 64 opening and left-control captures at two review widths and the corresponding live app sides, fullscreen, separate tabs and state retention. See checked.json, qa.log and ballot.log. Test submissions used disposable storage.

## First-party archive

extract.py searched 1,202 integrity-checked candidates from study 510 and indexed 215 pages with keyboard or focus language in keyboard.json. These are keyword hits. Selected passages in passages.log informed the checks below.

- [W3C slider pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider/) and [Carbon slider](https://www.carbondesignsystem.com/building-blocks/core/components/slider/guidelines) support checking the focused value one arrow step at a time.
- [W3C example](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/examples/slider-multithumb/) brings value feedback close to focus. Testing the visibility of the affected 3D part is our extension.
- [Scottish Government guidance](https://designsystem.gov.scot/guidance/accessibility) and [Carbon keyboard guidance](https://www.carbondesignsystem.com/building-blocks/foundations/accessibility/keyboard) inform visible focus and sequential navigation. The source widgets do not dictate the visual style of a 3D editor.
