Fork Terminal Skill Codebase Summary
This repository is a tiny Node.js utility, not a real server.
The main script lives in `server.js`.
It imports `exec` from `node:child_process`.
That exec call runs a macOS `osascript` command.
The AppleScript displays a notification titled "Node.js App".
The notification body says the server started successfully.
No HTTP listener or network port is created.
Errors from the shell command are logged to stderr.
On success, the script prints "Notification sent."
There is no dependency list or package.json in this repo.
The project appears to be a stub or prototype.
`env.sample` lists API key placeholders for Gemini, OpenAI, and Anthropic.
Those environment variables are not consumed by the current script.
`todo.md` outlines planned folders and docs to build out a skill.
The todo list mentions `.claude/`, `skills/`, and `tools/`.
It also references prompts and a `fork_terminal.py` tool.
At present, none of those planned files exist here.
The codebase therefore centers on a single macOS notification action.
Future expansion likely involves turning this into a full CLI skill.
