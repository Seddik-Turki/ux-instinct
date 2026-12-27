# UX Instinct interaction lab

[Open the live comparisons](https://seddik-turki.github.io/ux-instinct/) · [Install the skill](https://github.com/Seddik-Turki/ux-instinct) · [Upstream versions and licenses](https://seddik-turki.github.io/ux-instinct/sources.html)

The lab includes seven open-source examples and one original notebook. [Browse the 108 checks](https://seddik-turki.github.io/ux-instinct/checks.html) from [skill revision 1489278](https://github.com/Seddik-Turki/ux-instinct/tree/1489278). One coding agent used the skill's local checks to guide each patch. Both sides run from the same files, with `?mode=after` enabling the corresponding patch. Each example works separately or in the comparison shell. Run `python -m http.server 8080 --bind 127.0.0.1` from this branch to try it locally.

## Automatic selection

[Open the activation lab](https://seddik-turki.github.io/ux-instinct/activation.html) to compare 945c81e under the original name and 1489278 installed as fix-ui-interactions. Each of two models received the same eight bug reports and three unrelated edits, once per version. Both passed every repair check. Activation means a successful read of SKILL.md. The file tool was restricted to each isolated example and installed skill, with the shell disabled. No prompt named the skill. The examples use fictional data. These results describe that setup and sample only.

## Reproduce the comparisons

| Demo and skill checks | Same task on both sides | Original | Changed |
| --- | --- | --- | --- |
| [Excalidraw embed](board/patch.txt) · reentry, editor | Add a step, then reload | Returns to the starter diagram | Restores the drawing in the same tab |
| [React Shopping Cart](cart/patch.txt) · checkout, dialog | Add two of the first shirt, reload, reopen the drawer and press Esc | Empty basket, drawer stays open | Two shirts and $21.80 subtotal. Esc closes the drawer and returns focus |
| [Socket.IO Chat](chat/patch.txt) · chat, feed | Receive 12 replies, scroll back up, then receive 12 more | First messages remain visible | Follows replies at the bottom and holds position while reading earlier messages |
| [Field notebook](voice/app.js) · voice, chat | Start simulated speech and switch rooms | Late words appear in the wrong draft | The interrupted session cannot change either draft |
| [TodoMVC](todo/after.js) · undo | Clear both completed tasks, add another item, then reverse the clear | Two removed tasks stay gone | Original order and completion flags return. The new item survives. |
| [Vue Grid](grid/after.js) · search, navigation | Search for Lee, reload, then try Esc | Reload returns the original four rows | One match remains after reload. Esc restores all four. |
| [CodeMirror](editor/after.js) · reentry, edits | Replace and select the title. Reload in the same tab with storage allowed | Original title returns | Text and selection return without autofocus |
| [Three.js](orbit/after.js) · media, manipulation | Zoom in, double-click to reset, then focus the canvas and press F | View remains zoomed. F does not toggle fullscreen. | Initial camera returns. F enters and exits fullscreen in a supporting browser. |

## Evidence and limits

We compared both standalone pages for each example in Chromium-based Edge at 1360 × 900 and 390 × 844 CSS pixels, device scale 1. With images loaded, the pointer off products and the text caret hidden, the initial RGB screenshots had zero differing pixels in all sixteen pairs. The camera reset was compared at the same focus state. The visible keyboard focus ring is intentional. Fullscreen, new tabs and the interactions above were tested on desktop. The narrow view is a browser viewport simulation.

The eight original demos illustrate selected fixes. The separate activation lab measures skill discovery. Neither test measures human preference. The comparison shell triggers scripted actions for convenience. To test discoverability, open the standalone pages and give participants a task before explaining the shortcuts.

The original notebook uses a timer and two sample drafts. It never requests microphone access. Both versions share one script. The After guard checks session, destination and text selection. The comparison is an illustration of the skill in use.

The visuals are shared across each pair. Upstream examples use local dependencies, synthetic starting content or a seeded scene as described in [the source notes](sources.html). The differences after interaction include contextual feedback, such as an Undo action or a match count. The repository's MIT license applies to original additions. Bundled projects, documentation, styles and fonts retain their own notices in [licenses](licenses/).

## README recording

The short TodoMVC recording runs the local before and after pages. It clears both completed rows, adds a new task to both lists and chooses Undo in the updated list. The comparison captions and highlights are presentation aids. The final state contains three rows in the original and five in the updated example. The desktop capture uses the same sample data as the live demo.

## Static check catalog

After changing catalog.js, run python build_checks.py and commit the regenerated checks.html. The checks can be read without JavaScript. JavaScript adds filtering and opens deep links.
