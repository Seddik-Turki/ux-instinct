# Landscape editor study

[Blind comparisons](http://127.0.0.1:48731/522/Review) · 12 Marquee pairs from Sol 6.2 and Astra 6.3. Review [the primary study](http://127.0.0.1:48731/518/Review) first if you want a fresh first impression. Each new pair compares a generated app with a local layout adjustment to that same app. All original generation conditions contribute equally. No further paid generations ran. The model and changed side are hidden until reveal. The layout differences themselves are visible.

Start with Left wing, Right wing or Opening. Select either capture to enlarge it. Rate the design before opening Try live apps. Select A or B alone and Landscape on a wide display to reproduce 680 × 360. Full screen and New tab use the available display, where both versions may look identical. Submit votes saves partial or full reviews locally.

## What changed

In all 12 original builds, moving keyboard focus to the first slider at 680 × 360 scrolled the upper portion of the model outside the viewport. The first attempt to resize the scene left two sliders obstructed. One flex parent still allocated the old height. A canvas in another app extended beyond its smaller wrapper. A caption, a toolbar and a plan overlay also needed clearance.

final.py reserves vertical space for each build's controls, constrains the offending parent or canvas and adjusts the page position on Tab into the slider. It leaves the camera alone. A short-screen media query scopes the adjustment. The artwork can become smaller. Some page headers, side navigation and surrounding instructions scroll outside the frame. The prototype targets this particular viewport and starting pose. No claims about other zoom levels, real touch input or every viewport within the query.

## Evidence

- inspect_stage.py and dom.log identify the dimensions and containers. replay.py is the initial attempt. Run baseline.py and final.py from here with Edge and Playwright to collect missing evidence. Use a fresh directory for independent replication.
- gallery.py checks all 24 matched slider changes per condition against starting angles and writes 72 images into the review. Both conditions start with the same application code and use the same keystrokes. The older captures of the second slider followed a hold and Undo, which changed the initial pose for four builds. This review captures both sliders before that test.
- audit.py found the entire scene container and a focused, unobstructed slider in 0/24 original and 24/24 adjusted states. That is a geometric test. Visual inspection of the artwork is separate. All 12 drags in each condition changed the angle without page movement and retained it when returning to portrait.
- verify.py checks the images and side assignment at 390 and 1280 px, the live frame contents for all pairs on desktop and the first pair on mobile, and desktop fullscreen and independent tabs on the first pair. ballot.py exercises submission, refresh, vote locking and retry with disposable storage. live.py repeats Tab and ArrowRight in the embedded review.
- candidate.py builds UX Instinct 2.18.35 from the frozen 2.18.34 candidate. The inline guidance now asks for a Tab test at 680 × 360 with the model and slider together. The supporting reference covers sizing, focus and overlays. Across 128 archived briefs the cue changed for 14, from 1,447 to 1,446 characters. All 263 package tests passed. No generated model has yet used this revised cue in this study. This manual repair study cannot measure adoption or overall design preference.

## First-party archive

focus_sources.py screened 9,582 records across seven collections, yielding 3,065 unique texts from the selected organizations and 45 keyword matches. read_sources.py verifies the digests of five selected passages. The [W3C keyboard guidance](https://github.com/w3c/wai-aria-practices/blob/7a4a3977f6a6939737a72e12a2845a82d97b446c/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.md) explains scrolling when focus moves. The [NHS service manual](https://github.com/nhsuk/nhsuk-service-manual/blob/7af567d3a3533af285dce082a4ae38b1e6783eb4/app/views/accessibility/new-criteria-in-wcag-2-2.njk) and [Microsoft keyboard guidance](https://github.com/microsoft/Microsoft-Accessibility/blob/b2d6e3ea153b52650a728a05953e55cea7920df5/Accessibility-Considerations-Toolkit/considerations/4.2.7-keyboard-interaction.md) discuss controls covered by other interface elements. Keeping the manipulated object visible alongside its control is our application-specific extension, based on the observed failure.
