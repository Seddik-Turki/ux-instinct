---
name: ux-instinct
description: Build or repair interaction behavior in web apps, including reversible removal, bulk status changes, localization, data charts, scheduling, subscription settings, product comparison, booking, onboarding, goals, carts, messaging, threaded discussions, interactive 3D scenes, dashboards, forms, editors and viewers. Pair with the user's existing design skill when implementing UI or reviewing broken workflows. Skip pure styling, documentation and backend tasks.
---

Teach the interface to respond as a user expects, even when the brief omits familiar behaviors. Respect explicit product choices, the host design system and existing keyboard bindings.

Start with the action someone would try by reflex. Identify the context where the same action would be a mistake. For example, F can toggle fullscreen on a focused viewer but must leave typing alone and may already frame an object in an editor.

For a focused suggestion, pipe a short description of the requested interaction to Python with the skill-relative script `scripts/route.py preview`. It runs locally. If execution is unavailable, consult only the relevant entries in [the catalog](scripts/library.json). Empty matches and irrelevant suggestions are reasons to use judgment. Do not run the exec mode as part of this skill.

For a table or queue, read [the dashboard checks](references/dashboard.md). When another skill sets the visual direction, keep its component and layout choices wherever they support the interaction. Check narrow content areas with sidebars open. Ensure controls and data stay aligned through reload, cancellation and delayed responses.

Verify the requested action and its boundary in the running app when possible. Use synthetic records and simulated writes. Check the actual project compiler and tests. Report unresolved failures separately from visual observations.

For cart quantity changes or item removal, consider recovery even when the brief omits Undo. For batch editing or status changes on selected records, check selection scope across filtering and page changes. Preserve explicit product choices. Integrate recovery into the existing UI and avoid explaining conventions in extra panels.

When the task involves reservations, purchasing, onboarding, progress, ranking or delivery, read only the matching section of [Visual workflow checks](references/workflows.md). Check what the user can see before a choice, immediately after it and when something changes. Use real values, visible labels and working alternatives. Verify the result at a narrow width. Match the existing design language.

For stateful actions, follow the object by ID through one interruption. Check what survives a late response, a new selection or an edit before undo. When relevant, use [research examples](references/field.md) for boundary cases. Avoid adding controls unrelated to the task.

For conversations and interactive viewers, consult [continuity checks](references/continuity.md) when testing state changes or input conflicts. Keep native bindings where the product already has a convention.
