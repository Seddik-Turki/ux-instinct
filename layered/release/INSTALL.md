# UX Instinct · project setup

Use Python 3.10+ and a current Codex CLI. Run these commands from the extracted directory. Choose one integration.

## Automatic project hook

    python test_router.py
    python install.py "C:\path\to\project"

Review the local files, then use /hooks in the trusted target project to review the UserPromptSubmit command. See [Codex hooks](https://developers.openai.com/codex/hooks). The command references this Python interpreter and the project by absolute path. Keep the environment available. Avoid committing machine-specific paths.

The installer adds a handler to .codex/hooks.json and copies the router and library into .codex/ux-instinct. It leaves other handlers in place. Remove an older UX Instinct AGENTS.md block using its own installer before installing. Avoid duplicate guidance from other installations. To undo this installation run

    python install.py "C:\path\to\project" --remove

Modified installations need manual review. No global installation is needed.

## Preview or run one request without a hook

    echo Build a chat composer | python package/route.py preview
    echo Build a chat composer | python package/route.py exec -C "C:\path\to\project"

Preview returns topic names and guidance. Exec forwards the prefixed request to your configured Codex CLI with its normal permissions and model connection. Only use exec in a project without this hook. Use UTF-8 input. The router itself reads locally and has no network calls or prompt log.

## Boundaries

English keyword matching selects up to three topics from the request. It favors a final task section and stops before common markup or code delimiters. It cannot inspect the app or infer all implicit context. Static and unrelated prompts can bypass guidance. Check preview on your own phrasing. The 740-character cap is a text bound, not an exact token limit. The hook and CLI use the same selector. The model study tested CLI-style prefixing. Native hook delivery was tested with simulated events only.


Use this prototype in UI-focused projects. In a small, deliberately mixed diagnostic, 10 of 12 UI prompts received exactly the intended topics and 6 of 12 unrelated prompts received no guidance. Requests about documentation, migrations or summaries can activate rules by naming a widget.
