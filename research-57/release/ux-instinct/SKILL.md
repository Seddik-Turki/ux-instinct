---
name: ux-instinct
description: Complement a frontend design skill when building or fixing interactive web apps. Add familiar behavior to messaging, 3D viewers, editors, carts, dashboards, forms, bulk actions and other workflows. Preserve the visual design. Skip pure styling, static content, documentation and backend tasks.
---

# Design first

Follow the user's brief, design skill and project system. They own the composition, typography, spacing, imagery, motion and component choices.

For a new app, build the designed screen and primary flow before loading interaction references. Include requested controls and accessible semantics from the start. For existing UI, use its current state as the baseline. For a review, inspect the interface without editing it.

Keep a reference to that first screen at the target sizes when possible. Identify its focal point and primary action. Preserve them through the next pass.

## Interaction pass

After the design exists, pipe the original task to `python scripts/route.py preview` relative to this skill. If unavailable, read only the matching entries in [the catalog](scripts/library.json). If a project hook already provided a checks command, use that once instead. Skip unsupported or irrelevant suggestions.

Trace what a user would try by reflex and where it would be a mistake. Patch the smallest relevant part of the implementation. Skip absent features. Preserve the renderer, content and storage keys. A simple chat needs draft continuity even if it has no attachments or threaded replies.

- Start with state, focus, keyboard, gestures, history and recovery. Reuse existing handlers and controls. Honor existing shortcuts, text entry and composition.
- Keep secondary actions in context. Show Undo after removal and batch tools during selection. Preserve discoverability, keyboard access and touch alternatives. Avoid permanent hints, duplicate controls and extra panels for optional features.
- If an action needs a visible change, use the host's components and visual hierarchy. Preserve the main content area. A viewer shortcut can use the existing fullscreen action. A conversation can preserve drafts without changing its navigation.
- Respect explicit scope. Keep visual changes needed for the brief, accessibility or a demonstrated usability problem. In a behavior-only task, leave unrelated markup and styles alone.

For deeper verification, use only the relevant sections of [scheduled sends, message search, snapshots and tree selection](references/commands.md), [undoing review decisions, conflicting saves and orientation](references/decisions.md), [message corrections, document review, recovery and 3D selection](references/reentry.md), [conversations and viewers](references/continuity.md), [queues and dashboards](references/dashboard.md), [charts, linked views and tables](references/analytics.md), [purchases and progress](references/workflows.md) or [interruption cases](references/field.md).

For research-backed examples and limits when a behavior is ambiguous, consult [evidence and counterexamples](references/evidence.md) only for the active interaction.

## Check both outcomes

Load the final artifact in a clean browser when available. Check startup errors and perform the primary action. Repeat after the last change. If the app stores a recovery copy, close all tabs and open that copy through normal navigation. Read it, then reopen the original. Viewing a copy must leave the original unchanged. Require an explicit restore action to replace it. Exercise one conflicting context with synthetic data in an isolated test. Keep injected errors, delays and diagnostic controls out of the shipped flow unless explicitly requested. Compare the resting screen before and after at matching sizes, then trigger the changed state. Look for clipped controls, displaced content, extra visual weight and lost focus. Remove incidental visual changes. Keep necessary fixes. Report what you actually verified and any remaining uncertainty.

