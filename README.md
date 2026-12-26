# UX Instinct

**Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.**

UX Instinct is an open-source skill for coding agents. It checks the interactions people try out of habit, from pressing **F** in a 3D viewer to undoing a bulk delete. Pair it with your design skill to keep the look you chose.

**[Try 8 live demos](https://seddik-turki.github.io/ux-instinct/#todo)** · [Browse the live catalog](https://seddik-turki.github.io/ux-instinct/checks.html) · [View on Skills](https://www.skills.sh/seddik-turki/ux-instinct/ux-instinct) · [Installation options](#install)

~~~sh
npx skills add Seddik-Turki/ux-instinct
~~~

### Can you undo a bulk delete without losing new work?

[![TodoMVC. Clear two tasks and add Ship the demo. The updated list restores both deleted tasks and keeps the new one.](https://raw.githubusercontent.com/Seddik-Turki/ux-instinct/gh-pages/undo.gif)](https://seddik-turki.github.io/ux-instinct/#todo)

[Try it in your browser](https://seddik-turki.github.io/ux-instinct/#todo) · [Inspect the Undo patch](https://github.com/Seddik-Turki/ux-instinct/blob/gh-pages/todo/after.js)

## Same design, different behavior

Use the purple button to try the same action on both sides, or open either app in its own tab. The Excalidraw example uses the embedded editor. The storefront uses a sample catalog and chat uses simulated teammates.

| Live example | Try this | What changes |
| --- | --- | --- |
| [Excalidraw embed](https://seddik-turki.github.io/ux-instinct/#board) | Add a step to the diagram and reload | The drawing returns in the same tab |
| [React Shopping Cart](https://seddik-turki.github.io/ux-instinct/#cart) | Add two shirts, reload, reopen the basket and press Esc | Quantities and subtotal return. Esc closes the drawer and restores focus |
| [Socket.IO Chat](https://seddik-turki.github.io/ux-instinct/#chat) | Receive replies, scroll up and receive another batch | Follow new replies at the bottom without losing your place while reading older messages |
| [Field notebook](https://seddik-turki.github.io/ux-instinct/#voice) | Start simulated dictation in Canopy and switch to Tide | A late transcript leaves the other room’s draft intact |
| [TodoMVC](https://seddik-turki.github.io/ux-instinct/#todo) | Clear completed tasks, then add another | Undo restores the removed tasks without losing the new one |
| [Vue Grid](https://seddik-turki.github.io/ux-instinct/#grid) | Search for Lee and reload | The query and match survive. Esc clears the search |
| [CodeMirror](https://seddik-turki.github.io/ux-instinct/#editor) | Edit and select the title, then reload | The tab remembers the draft and selection when session storage is available |
| [Three.js](https://seddik-turki.github.io/ux-instinct/#orbit) | Orbit the scene, double-click, then press F | Reset the camera and toggle fullscreen with the canvas focused |

The opening screens matched pixel for pixel in our desktop and phone-size Edge checks. The lab includes seven skill-guided patches to open-source examples and an original notebook demo with simulated dictation. The notebook never requests microphone access. These examples demonstrate behavior and do not measure agent success rates or user preference. [Test method](https://github.com/Seddik-Turki/ux-instinct/blob/gh-pages/README.md) · [Sources and licenses](https://seddik-turki.github.io/ux-instinct/sources.html)

## Install

The Skills CLI command above installs the skill in your chosen project. Review the source before installing. For a reviewed local checkout, run the following from the destination project.

~~~sh
npx skills add /path/to/ux-instinct --skill ux-instinct
~~~

For a manual install, copy only [skills/ux-instinct](skills/ux-instinct) into the agent's skills directory. In a Codex project, the resulting file is `.agents/skills/ux-instinct/SKILL.md`. Keep its scripts and references alongside it. Start a new session.

### Automatic activation

Codex can select the skill from an ordinary app brief. For example, try “Build a team messenger with message search.” The model decides whether to load the skill. You can also name `$ux-instinct` explicitly.

The default skill neither installs a prompt hook nor invokes another agent. The Python router reads its packaged rules locally. The host agent still handles the brief as usual.

If Codex skips the skill on small fixes, you can give it a standing instruction. After installing in the project, add this line to the project's `AGENTS.md` and start a new session.

> When building or fixing an interactive web interface, read .agents/skills/ux-instinct/SKILL.md and apply its relevant checks. Skip styling-only, static, documentation and backend work.

This relies on the model following the instruction. Remove the line to return to default selection.

If you want a rules-based check on every submitted prompt, see the [optional Codex hook](integrations/codex.md). It requires a separate decision and review. Use one activation method per project. Existing hook users should read the migration instructions before switching.

## What it checks

| When you build… | Try this |
| --- | --- |
| A 3D viewer | Toggle fullscreen from the viewer, then type **f** into a search field. Only the first action should change the view. |
| A chat app | Type a long draft and rotate the phone. Can you still see the caret, the latest message and Send? |
| A dashboard | Select several rows, apply a bulk action and undo it. Check exactly which rows changed. |
| A checkout | Apply a coupon and change the quantity before the result arrives. Verify the payable amount. |
| A shared workspace | Open an invitation with a different account. Check the destination and role before joining. |
| A voice input | Cancel dictation and switch rooms. A late result must leave both drafts intact. |
| A document editor | Undo an edit while typing. Check that the editor handles it without changing the surrounding app. |

The agent starts with your brief and visual design. It selects checks for supported actions, tries the flow, and compares the screen before and after. The [interaction catalog](skills/ux-instinct/scripts/library.json) stays on disk until needed.

The [check library](https://seddik-turki.github.io/ux-instinct/checks.html) shows the guidance for each interaction. For a blind comparison or usability study, see [how to evaluate an interaction](skills/ux-instinct/references/evaluation.md).

## Contribute

If a demo helped you catch something in your app, [star UX Instinct](https://github.com/Seddik-Turki/ux-instinct) so you can find it again.

Found an interaction your agent missed? [Open an issue](https://github.com/Seddik-Turki/ux-instinct/issues/new) with the brief, the action you tried and what you expected to happen.

[MIT License](LICENSE)
