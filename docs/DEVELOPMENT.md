# Environment, commands, and checks

Keep this document in English. Record the actual config and results. Run commands from the repo root unless stated otherwise. Mark proposed, sample, and untried commands as such.

## Template maintenance

The sync script keeps the Codex and Copilot rules in sync. It needs Python 3.11+ and the standard library. The app can use any suitable stack.

| When | Who runs it | Command |
| --- | --- | --- |
| Generate the Copilot copy after editing AGENTS.md | AI | `python scripts/sync_instructions.py` |
| Check the copy after generation or during CI | AI / CI | `python scripts/sync_instructions.py --check` |

Run the generator only when the rules change. The `--check` option only reads files. Use `python3` if that is the command on your machine.

The workflow in `.github/workflows/template-checks.yml` checks only that the rules match. Add app checks and CI after choosing the stack.

## App environment and commands

There is no app code, app dependency, or app test yet. After setting up the project, record actual versions, config, startup order, and relevant commands. Remove entries that do not apply or mark them as such.

| Purpose | Actual command | Prerequisites or side effects | Last result |
| --- | --- | --- | --- |
| Install dependencies | Not set up | Pending | Not run |
| Start locally | Not set up | Pending | Not run |
| Formatting, static, or type checks | Not set up | Pending | Not run |
| Relevant tests or full test suite | Not set up | Pending | Not run |
| Build, integration tests, or migrations | Not set up | Pending | Not run |

When environment variables are needed, create an `.env.example` with no real secrets. Explain each variable and how to set it safely. Keep real credentials local or in a secret store. Follow the task's permissions for external calls and writes.

## Verification requirements

- Run baseline checks based on risk and rerun affected checks after edits. Cover normal, edge, and failure cases as needed.
- Before delivering a minimum working feature, run each agreed core workflow through the user's entry point. Record prerequisites, steps, sample input, and actual output. Check the result's structure and content. Mark workflows that failed or did not run as incomplete.
- Reproduce bugs before fixing them when possible. A regression test should catch the original bug. Keep valid checks in place.
- For docs, check facts, links, and the diff. For UI changes, check the actual page and relevant states.
- Report commands you ran, actual results, existing failures, and anything left unchecked. Confirm the allowed scope before using live services, incurring costs, or accessing production data.

Use test resources and minimum permissions in app CI. Configure remote protection separately if checks should block merges.
