# UX Instinct · compact automatic setup

Extract the installer archive outside your project. With Python 3.10 or newer, run from the extracted folder.

```powershell
python install.py "C:\path\to\your-project"
```

This edits one project file, `AGENTS.md`. It appends a marked block, preserving existing text, or creates the file if absent. Check the diff. Start a new session in the project and use ordinary prompts. There is no background service or separate skill download. Only agents that load these project instructions will receive the guidance.

The default uses the shortest candidate that met the study criteria. You can also explicitly select a version or remove the block.

```powershell
python install.py "C:\path\to\your-project" --mode micro
python install.py "C:\path\to\your-project" --mode lean
python install.py "C:\path\to\your-project" --mode remove
```

Micro and Lean contain 80 and 143 tokens respectively under o200k_base. Both apply automatically to interactive UI tasks. Lean gives more explicit instructions about partial selections, retries, input composition and browser exits. Micro leaves more implementation choices to the agent. Review the two included Markdown files before choosing. Removal preserves other text, can leave a separator newline and leaves an empty file when this was the only block.

## Switching from the earlier release

Use the earlier installer's `--remove` command in the project before installing this edition. A pre-existing local UX Instinct skill or a different managed block stops installation to avoid duplicated context. For manual installations, check existing local and global guidance for duplication. The compact edition only manages its own project block. It does not install the optional named skill.

## Smoke check

Ask for a media viewer with fullscreen, search and editable captions. Check F with the viewer focused, then type “forest” into search. Test a dashboard with fake records by changing filters after selection, switching between drafts and saving twice under delay. Preserve intentional product-specific bindings and avoid tests that could affect live data.
