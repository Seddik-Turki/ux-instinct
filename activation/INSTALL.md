# UX Instinct · automatic project setup

Use this package in a Codex project where you want ordinary requests to benefit from the guidance. Python 3.10 or newer is needed for the installer. The installed skill itself is Markdown. There is no background process, telemetry or runtime dependency.

## Install in one project

Extract this archive into a separate folder. From that folder, pass the path of the project you want to configure.

```powershell
python install.py "C:\path\to\your-project"
```

The installer creates `.agents/skills/build-web-interactions/` with the single-file skill, Codex metadata and an installation manifest. It appends a marked copy of the behavioral guidance to the project's `AGENTS.md`. If that file is absent it creates it. The block stays available even when a runtime cannot read the skill separately. It costs context on every task in scope. Review the project diff before sharing it.

Existing user instructions stay in place. A different skill at the same path, a previous project-local `ux-instinct` folder or an existing managed block stops installation. Keep a copy of the earlier version outside the skills directory before switching versions. The installer does not modify your global configuration. For very large or custom instruction files, review `package/project.md` separately. Nested instructions and project-specific context limits can change behavior.

Start a fresh session in the project. Try a request you would normally make.

> Finish the interactions for this product viewer. It has fullscreen, search and editable captions.

Check that the button and keyboard both work with the viewer focused, that typing “forest” in search leaves the display alone, and that a pre-existing editor binding still works. For a dashboard, select a row, switch filters, select another row and preview the affected records in a disposable fixture.

## Skill only

```powershell
python install.py "C:\path\to\your-project" --skill-only
```

This skips the project instructions. Codex decides whether to use the skill. Catalog visibility alone does not ensure the guidance is applied. If your environment supports explicit selection, the new name is `$build-web-interactions`.

## Remove or change modes

```powershell
python install.py "C:\path\to\your-project" --remove
```

Use the same archive version that installed it. Removal checks the installed files and marked block. Unrelated project instructions and subsequent edits outside the block remain. If managed content has changed, review it manually. Remove the installed version before changing modes. This command handles installations made by this installer only.

## Verify the installer

```powershell
python test_install.py
```

The tests create temporary folders. They exercise installation, reinstallation, preservation of earlier text, removal, edited content, collision handling and the large-file guard.
