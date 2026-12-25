from inspect_manuals import *
def link(i,label):
 assert read(i)
 return '['+label+']('+pages[i]['url']+')'
s=f"""# Practical distinctions for the next candidate

The local public guide scan returned {len(pages)} candidate pages. Only the six pages linked here were used. Each record was checked against its pinned URL and digest. These are design precedents and test hypotheses, with no estimate of how often users experience a problem.

## What survives a switch

{link(9,'Mattermost’s sending guide')} describes returning to work in progress. {link(10,'Client preferences')} allow drafts to stay local. Test three different transitions separately. A room switch must preserve the message and its reply context. A reload should respect the existing persistence policy. Reopening in a fresh tab must not erase a queued operation. Avoid adding cross-device sync when the design calls for local drafts.

## A saved record needs a way back

{link(52,'Obsidian version history')} gives a path to inspect a version before restoring. A storage key plus a success notice is insufficient. After a conflict close the app. Open the recovered copy by a label that tells it apart from the active version. Check its contents, then return and verify that the original is still intact. Make the action contextual to a real conflict.

## Reviewing an edit differs from choosing a suggestion

{link(29,'VS Code’s review guide')} distinguishes individual decisions from changes to a file or set. In an editor, accept and reject applied to proposed revisions concern the text and the decision about it. Route to review history. Suggestions in an input or an autocomplete list require a separate keyboard model. When both coexist, scope each to its owning surface.

## A cancelled gesture can end without release

{link(59,'PlayCanvas input events')} describes browser cancellation. Its {link(55,'playback example')} ends seeking for either pointer release or cancellation. For an orbit viewer, test that the camera responds during drag, then remains still after cancellation and unpressed mouse movement. A return to the old angle and holding the last angle can both be valid. A color change on hover alone is ambiguous. Confirm geometry movement before scoring a failure.
"""
(root/'Manuals.md').write_text(s,encoding='utf8')
