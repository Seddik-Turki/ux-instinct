---
name: ux-instinct
description: Build or repair interaction behavior in web apps, especially carts, messaging, dashboards, forms, editors and viewers. Pair with the user's existing design skill when implementing UI or reviewing broken workflows. Skip pure styling, documentation and backend tasks.
---

Teach the interface to respond as a user expects, even when the brief omits familiar behaviors. Respect explicit product choices, the host design system and existing keyboard bindings.

Start with the action someone would try by reflex. Identify the context where the same action would be a mistake. For example, F can toggle fullscreen on a focused viewer but must leave typing alone and may already frame an object in an editor.

For a focused suggestion, pipe a short description of the requested interaction to Python with the skill-relative script `scripts/route.py preview`. It runs locally. If execution is unavailable, consult only the relevant entries in [the catalog](scripts/library.json). Empty matches and irrelevant suggestions are reasons to use judgment. Do not run the exec mode as part of this skill.

For a table or queue, read [the dashboard checks](references/dashboard.md). When another skill sets the visual direction, keep its component and layout choices wherever they support the interaction. Check narrow content areas with sidebars open. Ensure controls and data stay aligned through reload, cancellation and delayed responses.

Verify the requested action and its boundary in the running app when possible. Use synthetic records and simulated writes. Check the actual project compiler and tests. Report unresolved failures separately from visual observations.
