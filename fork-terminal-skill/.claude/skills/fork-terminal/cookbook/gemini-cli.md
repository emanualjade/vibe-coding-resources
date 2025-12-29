# Purpose

Create a new Gemini CLI agent to execute the command.

## Variables

DEFAULT_MODEL: gemini-3-flash-preview
HEAVY_MODEL: gemini-3-pro-preview
BASE_MODEL: gemini-3-flash-preview
FAST_MODEL: gemini-2.5-flash-lite

## Workflow

Follow these steps IN ORDER. Do not skip any step.

### Step 1: Learn the CLI (REQUIRED)

⚠️ STOP - You MUST complete this before proceeding:
Requirement: You MUST run the help command to understand the options. Do NOT skip this step even if you are familiar with the command.

```bash
gemini --help
```

Review the output to understand available options. Do NOT skip this even if you are familiar with the command.

### Step 2: Construct the Command

Ask yourself if you completed Step 1 and if you have not then you must go back and complete it.
Apply these rules when building the command:

- For `-m` (model): Use DEFAULT_MODEL unless user specifies otherwise
  - "fast" → FAST_MODEL
  - "heavy" → HEAVY_MODEL
  - "base" → BASE_MODEL
- Requirement: Always include `-y` for autonomous operation (YOLO mode)
- For prompts with interactive mode:
  - Use `-i "prompt"` to run an initial prompt AND stay in interactive mode
  - Positional prompts (without `-i`) run and exit immediately
  - Example: `gemini -m gemini-3-flash-preview -y -i "your prompt here"`

### Step 3: Execute

Run the constructed command via `fork_terminal.py`.
