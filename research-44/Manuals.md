# Practical distinctions for the next candidate

The local public guide scan returned 61 candidate pages. Only the six pages linked here were used. Each record was checked against its pinned URL and digest. These are design precedents and test hypotheses, with no estimate of how often users experience a problem.

## What survives a switch

[Mattermost’s sending guide](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/send-messages.mdx) describes returning to work in progress. [Client preferences](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/preferences/manage-advanced-options.mdx) allow drafts to stay local. Test three different transitions separately. A room switch must preserve the message and its reply context. A reload should respect the existing persistence policy. Reopening in a fresh tab must not erase a queued operation. Avoid adding cross-device sync when the design calls for local drafts.

## A saved record needs a way back

[Obsidian version history](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/Obsidian%20Sync/Version%20history.md) gives a path to inspect a version before restoring. A storage key plus a success notice is insufficient. After a conflict close the app. Open the recovered copy by a label that tells it apart from the active version. Check its contents, then return and verify that the original is still intact. Make the action contextual to a real conflict.

## Reviewing an edit differs from choosing a suggestion

[VS Code’s review guide](https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/docs/agents/run/review-code-edits.md) distinguishes individual decisions from changes to a file or set. In an editor, accept and reject applied to proposed revisions concern the text and the decision about it. Route to review history. Suggestions in an input or an autocomplete list require a separate keyboard model. When both coexist, scope each to its owning surface.

## A cancelled gesture can end without release

[PlayCanvas input events](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/user-interface/input.md) describes browser cancellation. Its [playback example](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/audio/controlling-playback.md) ends seeking for either pointer release or cancellation. For an orbit viewer, test that the camera responds during drag, then remains still after cancellation and unpressed mouse movement. A return to the old angle and holding the last angle can both be valid. A color change on hover alone is ambiguous. Confirm geometry movement before scoring a failure.
