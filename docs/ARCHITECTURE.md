# Structure and major decisions

Status: The app architecture is still open. Keep this document in English and update it as the code changes. Clearly label proposed designs.

## Current template

- `AGENTS.md` holds the core rules. `scripts/sync_instructions.py` generates `.github/copilot-instructions.md`. CI compares the two versions.
- `docs/PROJECT.md` holds requirements, `docs/DEVELOPMENT.md` holds environment details and actual commands, and `docs/PROMPTS.md` provides step-by-step prompts.
- For complex tasks, create a record in `docs/tasks/` using `docs/TASK_TEMPLATE.md`. Small changes can stay in chat.

## App structure

Fill in the relevant details when setting up the app.

| Item | What to record |
| --- | --- |
| One file or several | Prefer a single `.py` file for a simple Python project. Split complex projects by responsibility and explain why. |
| Entry point | A Python program calls `main()` under `if __name__ == "__main__":`. Use the standard entry point for other stacks. |
| Workflows | List the main functions, their order, inputs, outputs, and reusable helpers. Keep functions out of other functions. |
| Module relationships | List the files, what each does, and which modules depend on which. Use classes or abstract classes where they help. |
| Data and interfaces | Describe external systems, data flow, contracts, trust boundaries, failure handling, and compatibility. |
| Special files | Explain where generated files come from and how to regenerate them. Add local rules when needed and read them explicitly. |

## Major decisions

There are no app decisions yet. Record choices with a lasting impact. Keep day-to-day changes out of this table.

| Date and status | Problem and limits | Decision and reason | Other options, impact, and checks |
| --- | --- | --- | --- |

When a decision changes, keep its original reason and record what replaced it. Update the current structure above. Move decisions to a separate document if this section grows too long.
