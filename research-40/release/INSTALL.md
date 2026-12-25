# UX Instinct · v2.10 design-first candidate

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


## 2.8.1 pilot follow-up

The messenger pilot exposed artificial delivery failures. The selector now specifies normal delivery first and keeps injected faults in tests. Document suggestions no longer imply autocomplete on their own. This wording has local regression coverage. A fresh model trial is still needed.

## 2.8.2 review and recovery

Check that undo restores reversible decisions. Verify offered conflict actions work and notices leave controls reachable. The selection limits are unchanged.

## 2.9 contextual selection

The local selector also checks combinations of app context and actions, such as an unfinished form after refresh or a selected component in a CAD viewport. This is English pattern matching. Briefs can still be ambiguous. Run the preview for surprising results.

The 2.9.1 selector expands English complaint phrasing and filters messaging infrastructure in the absence of conversation features.

Version 2.10 adds scheduling, message search, file snapshots and linked scene trees. It keeps the existing routing budget.

Version 2.10.1 adds a visible selection check and interruption handling for 3D picking.

Version 2.10.2 adds stale-tab checks for scheduled jobs and implicit autosave routing.

Version 2.10.3 tests overlapping saves and selection on dense geometry.

Version 2.10.4 checks idle writes and tab-local navigation after concurrent editing.

Version 2.10.5 strengthens recovery checks for duplicate list labels and matching timestamps.

Version 2.10.6 checks draft identity on return and visible selection contrast.

Version 2.11 covers implicit chat outboxes, shared queue writes and keyboard history for review actions.
