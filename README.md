# Agentic Coding Project Template

## Introduction

A shared template for Codex and GitHub Copilot. It defines how to organize code, check results, and ask for permission. Describe requirements and confirm decisions in chat. The AI writes the code and maintains the related docs.

Write prompts in English or Chinese. The AI writes project files in English. The [prompt guide](docs/PROMPTS.md) offers both languages in one file.

The template supports different stacks. Its rules keep workflow functions, shared helpers, and a clear Python `main()` entry point at the appropriate level and forbid nested function definitions. Simple Python projects can use one file. Complex projects split code by responsibility. A script generates the Copilot copy from the shared rules.

See the [GitHub guide](docs/GITHUB.md) for uploading and reuse and the [references](docs/REFERENCES.md) for the sources. The template uses the [MIT license](LICENSE). Client permissions, sandboxing, and CI enforce their own controls.

## Structure

```text
.
├── AGENTS.md                         # Source for the core rules
├── README.md                         # Project overview
├── LICENSE                           # MIT
├── .editorconfig                     # Encoding, indentation, and line endings
├── .gitattributes                    # Git text line endings
├── .gitignore                        # Local secrets and generated files
├── .github/
│   ├── copilot-instructions.md       # Generated from AGENTS.md
│   ├── pull_request_template.md      # PR goal, checks, and risks
│   └── workflows/template-checks.yml # Checks that both rule files match
├── scripts/sync_instructions.py      # Run after changing the core rules
└── docs/
    ├── PROMPTS.md                    # English and Chinese prompts
    ├── PROJECT.md                    # Goals, scope, and limits
    ├── DEVELOPMENT.md                # Actual commands, setup, and checks
    ├── ARCHITECTURE.md                # Entry point, structure, and decisions
    ├── TASK_TEMPLATE.md              # Record for complex tasks
    ├── GITHUB.md                     # Upload and start a new project
    └── REFERENCES.md                 # Sources and design choices
```

Choose the app stack and layout as part of the project. The AI creates `docs/tasks/` when it needs to record a complex task.
