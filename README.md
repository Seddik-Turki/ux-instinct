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

With the [Skills CLI](https://github.com/vercel-labs/skills), run the command above in your project and select your agent. Start a new session after installation.

For agents that discover skills in `.agents/skills`, run this from your project root.

~~~sh
git clone --depth 1 https://github.com/Seddik-Turki/ux-instinct.git .agents/skills/ux-instinct
~~~

For other agents that support [SKILL.md](SKILL.md), [download the ZIP](https://github.com/Seddik-Turki/ux-instinct/archive/refs/heads/main.zip), extract it, and place the folder in your agent’s skills directory as `ux-instinct`. Keep the references and scripts together.

Start a new session and use your usual brief. If your agent needs an explicit instruction, try this.

> Use UX Instinct to review my chat app. Keep the current design and test the main interaction on a phone.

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

The agent starts with your brief and visual design. It selects checks for supported actions, tries the flow, and compares the screen before and after. The [interaction catalog](scripts/library.json) stays on disk until needed.

The [check library](https://seddik-turki.github.io/ux-instinct/checks.html) shows the guidance for each interaction. For a blind comparison or usability study, see [how to evaluate an interaction](references/evaluation.md).

## Optional automatic activation in Codex

If you prefer a project hook, use this **instead of** installing the skill above. Run it from a separate checkout with Python 3.10 or newer.

~~~sh
git clone --depth 1 https://github.com/Seddik-Turki/ux-instinct.git
cd ux-instinct
python install.py "/path/to/project" --inline
~~~

Review the command in `/hooks`. The hook reads each submitted prompt locally and adds brief guidance for matching English requests. The router makes no network calls and stores no prompts. Your agent still processes the request as usual.

Preview the guidance offline.

~~~sh
echo "Build a team messenger with message search" | python scripts/route.py inline
~~~

To uninstall the hook, run this from the same checkout.

~~~sh
python install.py "/path/to/project" --remove
~~~

## Contribute

If a demo helped you catch something in your app, [star UX Instinct](https://github.com/Seddik-Turki/ux-instinct) so you can find it again.

Found an interaction your agent missed? [Open an issue](https://github.com/Seddik-Turki/ux-instinct/issues/new) with the brief, the action you tried and what you expected to happen.

[MIT License](LICENSE)
