# Purpose

Create a new Codex CLI agent to execute the command.

## Variables

DEFAULT_MODEL: gpt-5.2-codex
HEAVY_MODEL: gpt-5.2-codex
BASE_MODEL: gpt-5.2-codex
FAST_MODEL: gpt-5.2-codex

## Workflow

Follow these steps IN ORDER. Do not skip any step.

### Step 1: Learn the CLI (REQUIRED)

⚠️ STOP - You MUST complete this before proceeding:
Requirement: You MUST run the help command to understand the options. Do NOT skip this step even if you are familiar with the command.

```bash
codex --help
```

Review the output to understand available options. Do NOT skip this even if you are familiar with the command.

### Step 2: Construct the Command

Ask yourself if you completed Step 1 and if you have not then you must go back and complete it.
Apply these rules when building the command:

- For `-m` (model): Use DEFAULT_MODEL unless user specifies otherwise
  - "fast" → FAST_MODEL
  - "heavy" → HEAVY_MODEL
  - "base" → BASE_MODEL
- Requirement: Always include `--full-auto` for autonomous operation (low-friction sandboxed automatic execution)
- For prompts with interactive mode:
  - Use `codex "prompt"` to run an initial prompt AND stay in interactive mode
  - Use `codex exec "prompt"` for non-interactive (runs and exits)
  - Example: `codex -m gpt-5.2-codex --full-auto "your prompt here"`

### Step 3: Execute

Run the constructed command via `fork_terminal.py`.
