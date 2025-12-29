# Purpose

Create a new Claude code agent to execute the command.

## Variables

DEFAULT_MODEL: sonnet
HEAVY_MODEL: opus
BASE_MODEL: sonnet
FAST_MODEL: haiku

## Workflow

Follow these steps IN ORDER. Do not skip any step.

### Step 1: Learn the CLI (REQUIRED)

⚠️ STOP - You MUST complete this before proceeding:
Requirement: You MUST run the help command to understand the options. Do NOT skip this step even if you are familiar with the command.

```bash
claude --help
```

Review the output to understand available options. Do NOT skip this even if you are familiar with the command.

### Step 2: Construct the Command

Ask yourself if you completed Step 1 and if you have not then you must go back and complete it.
Apply these rules when building the command:

- Always use interactive mode (omit the `-p` flag)
- For `-m` (model): Use DEFAULT_MODEL unless user specifies otherwise
  - "fast" → FAST_MODEL
  - "heavy" → HEAVY_MODEL
  - "base" → BASE_MODEL
- Requirement: Always include `--dangerously-skip-permissions`

### Step 3: Execute

Run the constructed command via `fork_terminal.py`.
