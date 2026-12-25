# Chapter-specific undo history · 2.17.41 candidate

## Diagnostic

In the first revised Sol translation desk, each field has a separate frame. The app keeps textareas for other chapters hidden inside that frame. The original restored the intended draft after two Redos. The first Redo appeared to do nothing after two Undos.

history.py tests six minimal cases in Edge, twice each by keyboard and browser commands. After one insertion in A and one in B, the expected second editor values are empty, empty, Violet 826 and Violet 826. The two plain-text insertions use a single browser input event per marker.

| Method on chapter switch | Result |
|---|---|
| Reuse the textarea and set its value | Amber 715 appeared twice on first Redo |
| Replace the old textarea | Expected |
| Hide a textarea and use a second one in the same document | First Redo stayed empty |
| Reuse a frame and assign the textarea value | Amber 715 appeared twice on first Redo |
| Replace the frame | Expected |
| Keep separate frames per destination | Expected |

These are observed results on this Edge build. The probes do not establish universal browser behavior. Replacing an editor can discard undo history for an earlier chapter. The fixture tests isolation after switching, not preservation of earlier undo stacks. Prefer scoped native history where available. Check memory use before retaining editing documents for a large book.

## Change on a copy

counterfactual.py replaces the chapter switch's hidden-textarea cache with a freshly bound textarea on a copy of the first 2.17.40 Sol output. The original stays in research-195. All eight history sequences on the copy passed. Two immediate offline Send runs and two offline edit, switch and restart runs passed. The copy is an intervention, excluded from blind scores. Its behavior does not prove that future agents follow the new hint.

## Candidate

The new inline hint asks for separate editing documents by field and project in eligible standalone demos. It preserves the previous guidance on composition, project drafts and non-editor controls. The candidate passed 138 unit tests and disposable installation tests. The seven historical routing sets stayed unchanged. The translation test still has the general note-editor mismatch from 194. The archive is a local candidate only. No fresh hosted output has been scored for 2.17.41.

Run history.py and counterfactual.py in the local workspace. Matrix data, diagnostic outputs and source fingerprints accompany this report.
