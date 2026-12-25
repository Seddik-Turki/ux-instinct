# UX Instinct · 50 topics

Use Python 3.10+ and Codex. Run from this folder. Choose one integration per project. No global installation is needed.

## Automatic activation in a project

    python test_router.py
    python install.py "C:\path\to\project"

Review the files and command in a trusted project. Use /hooks in Codex to review the UserPromptSubmit handler. See [Codex hook documentation](https://developers.openai.com/codex/hooks). The local command reads your prompt and returns relevant guidance. The router has no network access or prompt logging. It cannot inspect app state. The benchmark measured the same guidance through an automatic CLI prefix. Native hook tests used simulated events.

The installer appends a handler in .codex/hooks.json and copies route.py and library.json under .codex/ux-instinct. The hook uses absolute machine-local paths. Avoid committing them. Keep your Python environment available.

If migrating from the 16-topic release, run its installer with --remove first. For a prior AGENTS.md block use the old installer's removal option. Review hand-edited installations before replacing them. To remove this release use

    python install.py "C:\path\to\project" --remove

## Preview or use a single prompt without the project hook

    echo Build a 3D website | python package/route.py preview
    echo Build an OTP input | python package/route.py exec -C "C:\path\to\project"

Preview returns the topics and guidance. Exec sends a prefixed request to your configured Codex CLI using normal permissions. Use UTF-8 input. Avoid using both integrations together.

## Known limits

Use this prototype in UI-focused projects. English intent and keyword matching can miss indirect requests or activate on maintenance tasks. At most four topics within 1,450 characters are added per request. See SOURCES.md for the complete catalog. Tests cover a narrow portion of each card. Use real keyboard, pointer, screen reader and mobile testing before shipping.
