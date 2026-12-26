# Optional Codex prompt hook

For normal use, install [the skill](../skills/ux-instinct) and rely on the agent's built-in selection. The following alternative runs a local rule check on **every submitted prompt** in a trusted project, including messages that do not match a rule. It requires Python 3.10 or newer.

## Review before enabling

Keep a separate checkout outside the target project and its skill discovery paths. Inspect [the router](../skills/ux-instinct/scripts/route.py) and [the rules](../skills/ux-instinct/scripts/library.json). Choose a fixed, reviewed version in a location other people cannot edit. Use an absolute path to a trusted Python interpreter. Review changes to these files before updating. The command can stay the same when the files it points to change.

You can preview a fictional request in the checkout without enabling a hook.

~~~sh
echo "Build a team messenger with message search" | python -I -B -S -X utf8 skills/ux-instinct/scripts/route.py inline
~~~

## Configure the project yourself

Use only one activation method in a project. In the trusted project's `.codex/hooks.json`, add the following example after replacing both paths. If hooks already exist, merge just the new handler into the existing list and keep unrelated entries. Use plain paths with no shell expansions. Windows paths can use forward slashes, for example `C:/Tools/Python/python.exe`.

~~~json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"/absolute/path/to/python\" -I -B -S -X utf8 \"/absolute/path/to/ux-instinct/skills/ux-instinct/scripts/route.py\" hook-inline",
            "timeout": 5
          }
        ]
      }
    ]
  }
}
~~~

Restart Codex if needed. Inspect the source and exact command in `/hooks` or the app's hook settings before trusting it. The router reads the prompt from standard input. It can return additional context to Codex. It has no prompt log or network client and never makes an approval decision. The normal host still processes prompts and any additional context.

## Remove or migrate

Disable the hook in Codex and remove only the handler you added. Leave other hooks intact. Remove the separate checkout only if you no longer need it.

For a project configured by the previous installer, use its original trusted checkout and its documented `python install.py "/path/to/project" --remove` command before enabling either new method. If it reports a conflict, inspect the project configuration before making changes. Updating the default skill alone cannot remove a previously enabled project hook. Recheck `/hooks` for duplicate entries.

[Codex skill discovery](https://learn.chatgpt.com/docs/build-skills) · [Codex hook review and trust](https://learn.chatgpt.com/docs/hooks)
