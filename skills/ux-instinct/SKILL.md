---
name: ux-instinct
description: Anticipate and verify unstated user interactions when building or reviewing interactive web apps, especially dashboard navigation, interrupted edits, selection, and keyboard shortcuts. Skip purely visual or static tasks.
---

# UX Instinct

Preserve the existing design system, user requirements, host skill decisions and component behavior. Work within the requested scope. On review requests, report findings without editing. On implementation requests, integrate missing behavior into the actual path users take.

Inspect the current route, active controls, platform and library defaults. Read the relevant field guide when needed.

- [Records and forms](references/records.md) for lists, bulk actions, detail navigation, forms and saves.
- [Input ownership](references/input.md) for shortcuts, media, editing and competing focus targets.

For each consequential gesture, identify its owner, intended visible outcome and a nearby situation in which the same action should do nothing or do something else. Prefer native behavior. Avoid adding global bindings or persistence by habit. If a convention conflicts with an existing action, preserve the existing action. If data could be lost or scope is ambiguous, keep the action reversible or request a product decision.

Verify pairs on synthetic data when tools permit. Try the expected action, then interrupt or change context and repeat. Observe the destination, active element, visible values and actual affected records. A success message alone proves little. Fix regressions within scope. Distinguish observed passes from inferred behavior and untested cases in the requested output format. Never mutate live user records to test a hypothesis.
