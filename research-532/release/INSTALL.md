# UX Instinct · 2.18.41 candidate

## Visual review

The optional reference includes label contrast, layout breakpoints and preserving emphasis. The inline hook adds a small-text contrast check for room drafts and hinged controls when space permits. It preserves the 1,450 character limit. The default lookup is unchanged. The inline room draft check now tests the last line and a thread message together at 680 x 360. The portable review also checks for a focused editor outside the viewport.

## Narrow screens

The portable visual checks now include clipped controls and partially visible keyboard focus. This is a separate diagnostic update. These diagnostics remain optional.

## Visual review for conversations and narrow screens

This revision adds a check for blank SVG icons and floating controls that obscure other actions. For the [portable skill](ux-instinct/SKILL.md), keep the scripts and references folders beside SKILL.md. See [visual review](ux-instinct/references/visual-review.md) for optional browser checks. No script runs automatically. The inline prompt hook adds short visual checks for room drafts and adjustable 3D parts when the relevant interaction is active and space permits. Keep any diagnostic code outside the app.

## Messaging recovery candidate

With --inline the chat + outbox combination adds a reminder for conflicting drafts. A new tab needs access to the confirmed alternatives after the original tabs close. For cancellation keep the other tab's newer text. Keep the ordinary composer uncluttered. Inspect a fresh session as well as a page reload. The default detailed path stays unchanged.

## Editing structured records alongside chat

When an edit includes prose among shorter fields, verify that undo stays in the focused editor. Keep drafts intact during unrelated recalculations. Keep native quantity inputs and check Up and Down after typing a draft. Try the offline state after typing at a short window height. Check that the footer covers neither totals nor the center of Send. Verify final standalone scripts parse and editors initialize. In a standalone plain-text demo with both editors visible, use separate editing documents for prose and chat and keep the original labels and tab order. A shortcut listener alone can pass Ctrl+Z while browser Undo still targets the last edit in a different field. Check both independently. Verify a confirmed IME composition persists on reload, and check that the connection switch fits narrow phone screens. Metadata alone does not need this guidance.

## Native history in self-contained textarea demos

For a standalone HTML workspace with separate textareas, verify native browser commands in addition to shortcuts. Type in notes and chat, then focus notes and undo. Focus chat and undo. Redo notes followed by chat. Compare both fields and focus at each step. If isolating native editing documents, preserve the layout, accessible names and tab order. Use source-checked messages between a sandboxed preview and each nested field. Never weaken the preview sandbox.

## Writing alongside chat

Keep the two editing histories independent even when the app has no version browser. Type in the notes and then the chat composer. Focus the notes and undo. Check that only the notes changed, then switch projects and come back. An empty history in one field should never undo something elsewhere.

## Holding an arrow key

When a user nudges a selected item with an arrow key, treat a hold as one movement. Begin history on the first actual change. End on keyup, blur or a focus change. Ignore a repeat that would move past a boundary. Leave text editing to the focused input.

Check the distinction with actual coordinates. Hold Right through six repeats and release, then undo once to reach the start and redo once to reach the end. Tap Left twice and undo once. The object should be one step left of the end. Edit the title and use Shift+Left to select one character without moving the object.

## Object lists

Use existing equipment names for keyboard selection. Leave unrelated panels and physical tables alone.

## Named layouts

An editable title on a 3D planner should keep keyboard placement available. While typing the title, arrow keys and text undo belong to the text field.

## Scene typography

Check text at narrow phone, split-pane and desktop widths. Use the rendered font to measure canvas labels. Keep the main view clear. Reposition labels when the camera changes, and suppress nonessential annotations before they obscure each other. Keep the object list readable and accessible.

## Keyboard placement in 3D

When a scene already lists movable objects, make the names keyboard reachable. Keep focus on the selected object as arrow keys move it in the displayed view. Record keyboard moves in undo history. Leave text editing and native inputs alone. Reserve grab cursors for actual targets.

## Writing workflows

The English inline router recognizes editing tasks described through a writing action, editable content and version history alongside team chat. For example, a producer can write show notes and revisit older versions. The inline check respects explicit read-only constraints. The detailed topic selector is unchanged.

## Concurrent drafts

Keep each nonempty composer stable while another tab edits the same room. Capture the visible draft revision at press or keyboard activation. During a held press, inspect the composer before release as well as the final transcript. Verify the newer unsent draft in a fresh tab.

## Reversible document history

For local document editors with chat and saved versions, inline guidance now calls for preview and restore. Archive current notes before applying an older version in one undoable edit. Close and reopen, verify both versions in the history UI and check the unsent chat draft. Respect explicit read-only and preview-only requirements.

## Recovery after all tabs close

In local mixed workspaces, save recoverable drafts by room. A fresh tab must find the latest unsent revision after the original session is gone. Test two rooms, close all tabs and reopen with persisted origin data alone. Then discard one draft and repeat. Keep delivery tied to the visible revision, including when someone else has since saved a newer one.

## Draft identity and committed input

The local mixed workspace reminder now requires a stable visible draft from activation through submission. Check mouse down, loss of focus, release, keyboard navigation to Send, and a second tab with newer unsent text. Verify the actual delivered text and the draft after reopening. Test confirmed composition before leaving the field. This is an experimental candidate evaluated with synthetic messages in Edge.

## Independent saves in local workspaces

When --inline sees localStorage in a mixed document and chat brief, check saves from two open tabs. Store changes by room and field and messages individually. Save a note in one tab and a chat draft in another, close in both orders and reopen. Also try sending distinct messages from both tabs. Separate keys do not resolve two edits to the same draft. Test that separately.

## Movement in a 3D workspace

Dragging or repositioning an unfamiliar object across a physical surface can now activate manipulation and viewer guidance. The optional --inline route reuses the existing short 3D guidance. Verify an interrupted move restores the original position without consuming redo, and that switching the camera preserves the placement. Check text undo separately. Evidence covers a stage planner, with earlier work on shelving.

## Native editing history experiment

When the existing mixed editor and chat route also sees standalone HTML and textarea requirements, --inline suggests a separate editing document per field and room. Explicit frame requirements and named editor technologies skip this experiment. The default detailed mode stays unchanged. This is an experimental pattern for synthetic standalone apps. Check your embedding policy, safe handling of pasted content, frame lifecycle, screen reader navigation, text scaling, composition and recovery on target browsers. The evidence covers one synthetic prompt in Edge.

## Independent undo in mixed workspaces

With --inline, the mixed editor and chat reminder now asks for undo and redo within the focused field and room. Check empty history, selection replacement and typing in groups. Try editing notes, then chat, then undoing notes before chat. Repeat in reverse order. Confirm the cursor stays in the requested field and the other draft survives reopening. Check native composition and menu actions separately.

## Mixed editor and chat candidate

For a project with a prose editor, versions, chat and an outbox, inline guidance covers text ownership across rooms and after sending. Check a switch followed by undo and redo in separate fields. Default detailed guidance is unchanged.

## Editor autosave candidate

With --inline, the editor + edits + versions route now advises saving only the changed document and avoiding stale collection writes. This was tested with edits to separate manuscripts in two tabs. Same-document conflicts need separate validation. The detailed default is unchanged.

## 3D guidance candidate

With --inline, the existing 3D manipulation and media route now covers pointer ownership, Ctrl/Cmd+Z and redo, text input focus and keeping the model clear of text. This is an experimental reminder tested on a shelving configurator. Review at narrow and wide widths. The default detailed path is unchanged.

## Optional shorter guidance

Use python install.py PROJECT --inline for the project hook, or pipe one brief to python package/route.py inline to inspect the guidance offline. The exec-inline adapter passes it to Codex. Use only one delivery method. Remove an existing managed hook with its installer and --remove before switching. Review the command in /hooks.

Default delivery still requests detailed checks. With --inline, three exact combinations get one design-first reminder instead. These cover editor + edits + versions, chat + outbox, and 3D manipulation + media. Thread and attachment detail requests retain the detailed path. Unmatched prompts receive nothing. Portable discovery stays unchanged. Shorter guidance can omit checks. Inspect the output for your task.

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

This version preserves existing send bindings across widths, distinguishes editorial decisions from autocomplete and asks the agent to verify competing edits through the interface. It asks for startup checks and a read-only preview before an explicit restore.

If you have a previous project hook, use its original installer to remove that managed copy first. The installer checks for unexpected modifications. Review changes if it reports a conflict. For the portable skill, keep a backup of any local changes when replacing that folder.

## Project instructions and topic selection

The portable skill includes a short action map. It lets the coding agent select up to three focused checks using the task and actual UI. The optional project hook still uses local English rules. It does not call a model. The hook alone cannot supply the new project instructions.

For an opt-in project setup, put the ux-instinct directory in .agents/skills and review [the project guide](PROJECT-GUIDE.md). Merge its section into the project's AGENTS.md once if you want it in normal project context. Keep any existing instructions. To remove the guide, remove only that section. The installer leaves AGENTS.md alone.

The guide uses existing agent context and needs no classifier service. Tool availability and automatic discovery vary by host. If a task has no relevant interaction, skip the pass.

The extra recovery check is for drafts eligible to persist. On a shared device follow the product's storage and privacy requirements. Do not persist secrets, passwords, one-time codes or payment details.

## Evidence for this preview

A standalone topic map handled the tested phrasings when models were explicitly asked to classify them. Two synthetic workshop runs with project instructions returned to the saved caret after an intentional action. Those studies tested separate components. The combined package has local tests only. Earlier full-app results used 2.14.0. No visual preference is inferred.

## Switching chapters or conversations

In a standalone demo with native plain-text editors, isolate both destination and field. Mount each editor on first use. In small demos, hide inactive editors in place and remove them from the tab order. Recreating them from saved text loses native Undo. Test editing prose then chat, undo prose first, then switch projects and back and check each history again. Large workspaces should use scoped editor state with bounded resources. Do not move an unfinished composition to a new destination. A hidden textarea in the same document can consume Undo even when its contents are out of sight. After switching, empty the new draft via Undo, undo once more, then redo. Check each intermediate value, focus, and what remains on reopen. Test native browser commands separately from shortcuts. Retain existing editor frameworks and their scoped history in real products.
