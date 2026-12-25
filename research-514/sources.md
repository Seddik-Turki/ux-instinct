# Framing and the visible area

sources.py sampled three first-party documentation repositories from the local archive. Of 911 records, 898 survived length and exact duplicate filtering. Keyword matches yielded 47 PlayCanvas, 17 Babylon.js and one F3D record. Some matches concerned collisions or shadows. camera.json records provenance and text digests. inspect_sources.py verifies selected text digests.

- [PlayCanvas projection](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/graphics/cameras/projection.md) and [camera settings](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/editor/scenes/components/camera.md) explain why the render area's aspect ratio matters for how much fits. Check the dimensions remaining after controls occupy their space.
- [Babylon.js camera behaviors](https://github.com/BabylonJS/Documentation/blob/c0c46285645b4cb278ee3fc795cd0aa3fe30a76a/content/features/featuresDeepDive/behaviors/cameraBehaviors.md) describes positioning around a mesh target. As a test, inspect the complete object at initial framing, including hinged parts.
- [F3D options](https://github.com/f3d-app/f3d/blob/b145cbf6c2a1104d5e107beb92d88b08237d6a67/doc/user/03-OPTIONS.md) distinguishes camera position, focal point and zoom. In a layout test preserve the user's chosen view when changing focus.

The local experiment changed page layout and focus scrolling. No engine code was imported. A scene can fit its own canvas while the page scrolls most of that canvas offscreen. Check both levels in a rendered view.
