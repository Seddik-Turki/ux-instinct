# Conventions to test after the freeze

These are candidate checks for the next release. They have no effect on the frozen round. Each link refers to a public product manual available in the local archive. The manuals illustrate conventions. The proposed tests are our own.

## Chat

[Zulip’s send-key setting](https://github.com/zulip/zulip/blob/23fcb17ac5830165a8925ecb87925f2714e19662/starlight_help/src/content/docs/configure-send-message-keys.mdx) gives a counterexample to a universal Enter-to-send rule. A multiline composer may use Enter for a line break. Preserve the app’s established preference and visible shortcut. For an existing Ctrl+Enter composer, test that Enter leaves the draft intact, Ctrl+Enter sends once, and an active IME sends nothing. A new compact messenger can retain the existing fallback.

[Mattermost’s draft settings](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/send-messages.mdx) distinguish the ability to resume in a view from the availability of a server-synced draft. [Replies](https://github.com/mattermost/mattermost/blob/337442fe8ea6eba5d8e7b5849a5e759d7b880c81/docs/main/end-user-guide/collaborate/reply-to-messages.mdx) introduce another destination within a channel. Test in-session room changes, page reload and synced clients separately. Where storage is supported, preserve the original recovery scope during a revision. Keep pending sends separate from drafts. Respect account boundaries and the product’s retention policy.

## Assemblies

[FreeCAD’s selection toggle](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_ToggleSelectability.md) distinguishes selection eligibility from visibility. [Selecting all instances](https://github.com/FreeCAD/FreeCAD-documentation/blob/0499378a238ce4c77c643b9cc4a03d0947381e45/wiki/Std_TreeSelectAllInstances.md) is an explicit operation. Test two occurrences of the same component sharing geometry. Picking one occurrence should affect its own row and highlight unless the user asks for every instance. A nonselectable reference part may remain visible. Respect the existing application’s rules for whether a pick can pass through it.

