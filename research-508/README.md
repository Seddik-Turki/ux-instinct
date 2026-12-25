# UX Instinct
### Candidate 2.18.32

Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.

Let the design skill establish the visual direction. UX Instinct then checks interactions that are easy to overlook, such as where Undo belongs when a text field and a 3D control share a page, or which draft a Send click can authorize after a tab switch.

## Try the automatic route

Use a disposable project for your first run. Extract this archive and open a terminal in the folder containing install.py. With Python 3 available as python, replace PROJECT with the path to an existing project directory.

```sh
python install.py "PROJECT" --inline
```

Review the project hook before enabling it in your client. The installer adds a UserPromptSubmit handler in .codex/hooks.json and managed files under .codex/ux-instinct. The hook selects local guidance from the brief. That text joins the model context. The installer does not set up the separate portable skill.

Try a normal request such as “Build a team chat for a print shop with shared drafts across tabs.” Inspect the guidance without installing anything by piping a brief to the router.

```sh
echo "Build a team chat for a print shop with shared drafts across tabs." | python package/route.py inline
```

To remove the managed hook, run the following from the extracted folder.

```sh
python install.py "PROJECT" --remove
```

Remove a previous managed version before changing modes or upgrading. If the installer reports a conflict, review the existing setup. Do not overwrite project hooks.

## Portable skill

For a client that discovers SKILL.md files, use the included ux-instinct directory as a complete skill. Keep its scripts and references together. Start with one delivery method per project to avoid duplicate instructions. Voluntary selection and automatic hook delivery are different tests.

## What to check

- Compare the opening screen with the original design at narrow and desktop widths. Look for floating controls hiding text.
- Send a message, enter a second draft, undo twice, redo and reopen. The first message should stay out of the draft. Repeat with another tab sending the first message.
- Switch tabs while holding Send. Return without releasing. Nothing should send yet. A matching click can send an unchanged revision once. A changed revision needs a fresh action. Releasing outside must leave the draft intact.
- Adjust a 3D part, undo, then cancel a second drag. Check that the first edit can still be redone.

This is an experimental distribution. This candidate adds a phone layout check to eligible chat prompts and an optional visual review reference. It has no new generation results yet. The previous benchmark tested 2.18.31. The samples do not establish general reliability, visual preference or voluntary skill activation. See SOURCES.md for the underlying research notes.


