# Round 39 · Working notes from public manuals

The index scanned 4,884 distinct archived documentation URLs across nine projects. It found 592 candidate pages, including 551 outside the previous filename-based list. Counts overlap. These are retrieval candidates. Only the sources linked below were used for these recommendations. Search matches alone can include unrelated work, such as coauthor synchronization matching a search for accepting revisions.

| Candidate family | Pages |
| --- | ---: |
| Sending | 73 |
| Reply context | 41 |
| Recovery | 226 |
| Review | 56 |
| Selection and framing | 281 |

## Preserve the binding

[Zulip's send-key guide](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/configure-send-message-keys.mdx) and [Mattermost's preferences](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/preferences/manage-advanced-options.mdx) show opposite initial choices for plain Enter. Mattermost also allows users to add a modifier to reduce accidental sends. This makes the existing send hint, product setting and handler the strongest evidence for a revision. Verify the behavior after window resizing and during composition. Changing how much space the editor has must not change what the same keystroke does. Avoid adding a settings panel to solve this in a small app.

## Keep the target as well as the text

[Zulip's quote guide](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/quote-or-forward-a-message.mdx) links a quotation to its original message. Test two messages with the same body. Quote the second, switch channels and return. Follow the quote to the correct original. If the target is unavailable, keep the draft and avoid redirecting to another message with similar text.

## Separate a write failure from a competing edit

[Obsidian’s sync troubleshooting guide](https://github.com/obsidianmd/obsidian-help/blob/50c20c5bae8441eb229711dd85c52f9c15f4e4b1/en/Obsidian%20Sync/Troubleshoot%20Obsidian%20Sync.md) offers automatic reconciliation or preservation of a conflicting version. [VS Code’s merge workflow](https://github.com/microsoft/vscode-docs/blob/0f8c8340ba4c3cfeee0946b69cc1eae0b6f192bc/docs/sourcecontrol/merge-conflicts.md) gives the person a choice when changes compete. The project hypothesis is to compare a draft with the version from which it began. If the stored revision has changed, reconcile independent edits or retain the competing copy before reporting success. An exclusive write lock by itself cannot determine what a stale textarea means. Reserving a conflict UI for a real collision protects the resting design.

## Decide what is selectable

[PlayCanvas entity picking](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/tutorials/entity-picking.md) distinguishes object collisions from a rendered selection pass and describes omitted objects allowing hits farther back. [The scene picker](https://github.com/playcanvas/developer-site/blob/0c73692416d4cb9d54b09c87757f47ad947ded58/docs/user-manual/graphics/cameras/scene-picker.md) supports asynchronous reads. Test stale pointer responses after navigation and an intervening selection. An item with disabled selection may deliberately allow selection through it. Preserve the product's policy. Test it separately from ordinary occlusion.

## Evidence boundary

Source text remains in the local archive. The index keeps URL and digest references. The named guide pages reflect archived product versions. The actions above are proposed checks for UX Instinct, separate from claims about third-party products. No published complaint counts are inferred.
