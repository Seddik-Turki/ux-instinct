# Leafpress landscape experiment

[Review four blind pairs](http://127.0.0.1:48731/514/Review). Select Landscape and toggle After arrow key. In Try live apps select A or B alone and Landscape for up to 680 × 360. A narrow review window may constrain the width. Full screen follows the actual display. New tab starts a separate session. Submit on the comparison page.

These are the four assisted Leafpress apps from 488 via 491 and 512. Each Sol 6.2 or Astra 6.3 generation appears with its own hand-modified copy. Layout change identifies the copy. Both sides used the same original guidance. This experiment tests the repair and does not measure a new generation or preference for a skill.

## Changes and observations

fix.py uses a short landscape media query, trims spacing and adjusts the space reserved for the scene. On Tab focus of a range it positions the control toward the bottom so the object remains visible. Pointer presses disable the repositioning. The pilot placed a drag caption on artwork in one build. The final canvas leaves 26 pixels for that caption. The artwork becomes smaller. A heading or surrounding navigation can remain partly outside the viewport.

At 680 × 360 the original four assisted apps all clipped the jacket after tabbing and increasing the first angle. In the four revised live screenshots I could see the complete jacket and the focused slider. See live/ and live.json. This observation applies to the default pose after one step. Arbitrary zooms and every size in the media query were not measured.

- audit.py and score.py checked both sliders across four sizes per copy. All 32 tests retained focus and hit targets, changed only the targeted angle and restored the values with the opposite arrow. No horizontal page overflow. Four pointer drags changed a value with no page movement.
- diff.py compared 36 non-landscape frames. 26 matched byte for byte. The other ten had small differences with no luminance difference reaching 20 out of 255 in the decoded comparison. See diff.log.
- verify.py checked the 64 image identities at two review widths, live side mapping, landscape sizing, fullscreen, independent tabs and state retention. live.py used real Tab and ArrowRight inside all eight live frames. ballot.py checked submission and retry with separate temporary storage.

[Source notes](sources.md) cover the separate archive search. The new generation protocols are [Marquee](../research-515/protocol.md) and [Fieldwork](../research-516/protocol.md).
