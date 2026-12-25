# UX Instinct · v2.4 candidate

Choose one method in a UI project. The portable skill supports normal discovery. The hook runs deterministic English routing. The pairing tool composes local design references for a single request.

## Portable skill

Copy the ux-instinct folder beside your existing design skills in the project's .agents/skills directory. Avoid overwriting an earlier copy. Invoke $ux-instinct with your usual design skill or let the agent choose it. Normal discovery depends on the client. The references and Python selector live alongside SKILL.md.

## Automatic hook

From the extracted package with Python 3.10+ run

    python test_router.py
    python install.py "C:\path\to\project"

Review the local files and approve the project hook through /hooks in a trusted Codex project. See [Codex hooks](https://developers.openai.com/codex/hooks). The installer adds a UserPromptSubmit handler in .codex/hooks.json and copies the local selector into .codex/ux-instinct. Existing handlers stay in place. Paths are machine specific. Remove an older project block or hook with its original installer first. To uninstall this edition run

    python install.py "C:\path\to\project" --remove

Keep your current design skill enabled. The hook adds selected interaction advice to the request without changing other skills. The command itself has no network calls or prompt log. Simulated events tested the installed command. Hosted builds measured a prompt prefix. Unapproved native hooks do not provide that guarantee.

## Combine local references

Use this method in a project without the hook. Pass trusted local Markdown files. Preview is the default. The tool reads the files and prints selected topics and guidance. With --run it sends both references and your request through the configured Codex CLI.

    echo Improve a task queue with bulk actions | python pair.py --host path/to/frontend-design/SKILL.md --host path/to/command.md
    echo Improve a task queue with bulk actions | python pair.py --host path/to/frontend-design/SKILL.md --host path/to/command.md --project path/to/app --run

Tested sources were [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) and [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md). No third-party skill text is bundled.

The catalog has 67 topics. The selector supplies up to four cards and at most 1,450 characters. Preview with python package/route.py preview on stdin. It can miss indirect requests and over-trigger on incidental mentions. A reviewed implementation and a generated first draft should be evaluated separately. Type-check, build and run the important actions before deploying.

## Routing changes

Cart quantity adjustments and reversible removal can select Undo automatically. Batch status changes and actions on selected records can select Bulk. Both topics take priority when a request matches many cards. This is a bounded English selector. Check the preview when the task contains negation or unrelated domains. The browser comparison used the deterministic router, not probabilistic discovery of SKILL.md.

## Workflow principles

Six optional topics fill unused space after the interaction rules. The limit remains four topics and 1,450 characters. The portable skill also includes references/workflows.md. See references/continuity.md inside the portable skill for messaging and 3D verification. The selector includes camera guidance only in relevant viewer contexts.
