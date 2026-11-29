# Sources and design choices

The sources below were reviewed on 2026-11-18. The template was simplified on 2026-11-21 based on user preferences. These sources informed the design choices for this project. Each source provides its own guidance. Their full rule sets and tools are separate from this template.

## Official sources

| Source | Idea used here |
| --- | --- |
| [OpenAI: AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | How the client finds repo, directory, global, and override instructions |
| [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/) | Keep project knowledge easy to find in the repo and make the entry point simple |
| [GitHub: Repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) and [support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) | Provide an entry point for Copilot and check which clients and features support it |
| [VS Code: Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) | Check which instructions were actually loaded, including linked files |
| [Anthropic: Claude Code best practices](https://code.claude.com/docs/en/best-practices) | Keep standing instructions short, explain how to verify results, and distinguish prompts from enforced controls |

Client behavior can change. The client determines how it finds project rules. Explicitly read docs and local rules when needed, and check that they were loaded.

## Open source and third-party practices

| Source | Ideas used and scope |
| --- | --- |
| [sammcj/agentic-coding](https://github.com/sammcj/agentic-coding) | Use rules that work across tools, work in small steps, and record handoffs. Keep plugin, model, and multi-agent choices open. |
| [github/spec-kit](https://github.com/github/spec-kit) | Connect requirements, plans, tasks, and checks. Use the tools the project needs. |
| [coleam00/context-engineering-intro](https://github.com/coleam00/context-engineering-intro) | Give requirements, examples, references, and checks their own places. Use judgment about file length and measured results. |
| [Simon Willison: First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/) | Run relevant baseline tests first and scale the checks to the risk. |
| [HumanLayer: Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) | Keep standing rules short and read details as needed. Use judgment about the number of rules. |

## Template choices

- AI fills in and updates project docs based on the user's requirements and decisions in chat. Prompts can be in English or Chinese. Project files are written in English, with both languages available in the prompt examples.
- The root rules are the single source. The agent generates a full Copilot copy so the core rules are available in both files. CI checks that they match.
- The user prefers workflow functions, no nested functions, a Python `main()` entry point, and a file layout that suits the project's complexity. These are project rules.
- Use classes and abstract classes where they help. Choose the framework, model, coverage, and file sizes to suit the project.
- Keep requirements, real commands, design decisions, and tasks in their own places. The prompt guide covers the work process, and the architecture doc holds decisions. This keeps duplicate content low.
- Get explicit permission for high-impact actions and reuse existing permission within its scope. Keep sandboxing, client permissions, secret management, and CI in place.

## CI sources and license

The workflow uses read-only permissions and pins the following previously reviewed commits.

- [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) at `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- [actions/setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0) at `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`.

The template uses the [MIT license](../LICENSE). Follow the licenses of any third-party code you reuse. Choose a suitable license for new project work and keep notices for reused content.
