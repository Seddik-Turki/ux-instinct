# UX Instinct · 2.14.1 routing experiment

First build the designed screen and primary flow. Keep the existing screen for changes to an app. Only then load the matching interaction checks and compare the result with the draft.

Choose one method in a UI project. The portable skill supports normal discovery. The hook runs deterministic English routing. The pairing tool composes local design references for a single request.

## Portable skill

Copy the ux-instinct folder beside your existing design skills in the project's .agents/skills directory. Avoid overwriting an earlier copy. Invoke $ux-instinct with your usual design skill or let the agent choose it. Normal discovery depends on the client. The references and Python selector live alongside SKILL.md.

## Automatic hook

From the extracted package with Python 3.10+ run

    python -m unittest discover
    python install.py "C:\path\to\project"

Review the local files and approve the project hook through /hooks in a trusted Codex project. See [Codex hooks](https://developers.openai.com/codex/hooks). The installer adds a UserPromptSubmit handler in .codex/hooks.json and copies the local selector into .codex/ux-instinct. Existing handlers stay in place. Paths are machine specific. Remove an older project block or hook with its original installer first. To uninstall this edition run

    python install.py "C:\path\to\project" --remove

Keep your current design skill enabled. The hook adds a short instruction with a local command for the selected topics. The agent runs it after the design exists. The agent needs Python on PATH and permission to read the selector. The hook cannot force timing or prove the agent ran it. If commands are unavailable, use the portable references or pass the preview output to the agent with the existing draft. The command itself has no network calls or prompt log. Simulated events tested the installed command. The pilot used separate calls for the design and targeted edits.

## Combine local references

Use this method in a project without the hook. Pass trusted local Markdown files. Preview is the default. The tool previews the initial instruction and the checks separately. With --run, design references and the brief precede the lookup instruction. This sends those references and your request through the configured Codex CLI.

    echo Improve a task queue with bulk actions | python pair.py --host path/to/frontend-design/SKILL.md --host path/to/command.md
    echo Improve a task queue with bulk actions | python pair.py --host path/to/frontend-design/SKILL.md --host path/to/command.md --project path/to/app --run

Earlier studies used [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) and [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md). No third-party skill text is bundled.

The catalog has 91 topics. The selector supplies up to four cards and at most 1,450 characters. Preview with python package/route.py preview on stdin. It can miss indirect requests and over-trigger on incidental mentions. A reviewed implementation and a generated first draft should be evaluated separately. Type-check, build and run the important actions before deploying.

## Routing changes

Cart quantity adjustments and reversible removal can select Undo automatically. Batch status changes and actions on selected records can select Bulk. Both topics take priority when a request matches many cards. This is a bounded English selector. Check the preview when the task contains negation or unrelated domains. The staged pilot applied the checks in a separate read-only generation call. It did not exercise automatic skill discovery.

## Workflow principles

Six optional topics fill unused space after the interaction rules. The limit remains four topics and 1,450 characters. The portable skill also includes references/workflows.md. See references/continuity.md inside the portable skill for messaging and 3D verification. The selector includes camera guidance only in relevant viewer contexts.

## Version notes

2.14.0 preserves existing send bindings across widths, distinguishes editorial decisions from autocomplete and asks the agent to verify competing edits through the interface. It asks for startup checks and a read-only preview before an explicit restore.

If you have a previous project hook, use its original installer to remove that managed copy first. The installer checks for unexpected modifications. Review changes if it reports a conflict. For the portable skill, keep a backup of any local changes when replacing that folder.

## English routing preview

This preview keeps the 2.13.8 behavior cards. It recognizes more ways of describing private conversations, delayed delivery, proposed wording, ongoing saves and parts in a 3D scene. The router separates descriptions of a product on its marketing page from actionable features on that page.

Try these requests with the preview command.

- Add DMs to the club roster.
- Make a proofreading desk for a publisher with accept and reject buttons on each proposed change.
- Build a 3D instrument explorer with a tree of components.

Inspect the selected topics and skip anything the product does not support. Router tests measure which advice is selected. They cannot establish that the host invokes the skill, that generated code works or that a design is preferred.

## Testing similar requests

This experimental router also checks incomplete answers, changes to the orientation of scene objects, and searches across chat channels. These examples exercise the boundaries of the English router.

- Orbiting the camera around fixed objects should not add object editing.
- A dashboard reporting how many visitors abandoned a form should not get advice to save drafts.
- Finding rooms by name is different from locating a message within them.

The experiment retains the previous design guidance and behavior cards. Round 58 generated the apps using the earlier 2.14.0 preview. This archive has only been evaluated for routing, installation and command behavior.
