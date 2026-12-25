# UX Instinct

**Teach AI agents how users intuitively expect software to behave, even when those behaviors were never explicitly requested.**

You ask an agent for a 3D viewer. It builds a beautiful scene with a fullscreen button. You press **F** out of habit. Nothing happens.

UX Instinct helps your coding agent catch details like that. It works alongside your design skill, keeps the visual direction intact, and checks the interactions that matter for the app you’re building.

## Install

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
| A document editor | Undo an edit while typing. Check that the editor handles it without changing the surrounding app. |

The agent starts with your brief and visual design. It selects checks for supported actions, tries the flow, and compares the screen before and after. The [interaction catalog](scripts/library.json) stays on disk until needed.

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

Found an interaction your agent missed? [Open an issue](https://github.com/Seddik-Turki/ux-instinct/issues/new) with the brief, the action you tried and what you expected to happen.

[MIT License](LICENSE)
