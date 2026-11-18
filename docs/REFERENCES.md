# 资料来源与设计取舍

核对日期：**2026-11-18**。以下是阅读后的设计归纳，不是某家公司发布的统一标准，也不保证代理绝对遵守。客户端功能应以当时官方文档和实际加载记录为准。

模板内容重新组织编写；没有把第三方仓库的规则全文复制进来，也不要求安装它们的工具或采用其完整流程。

## 官方文档与工程实践

| 来源 | 本模板采用的内容 | 使用边界 |
| --- | --- | --- |
| [OpenAI：Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 使用根 `AGENTS.md`，说明全局、项目、目录与 override 的加载差异 | 不假设每个子目录文件都会从根会话自动注入；需检查实际入口 |
| [OpenAI：Harness engineering](https://openai.com/index/harness-engineering/) | 仓库中保存可导航的项目知识，入口简洁，机械约束交给工具 | 借鉴知识组织方式，不照搬大型团队的目录规模或自动化程度 |
| [GitHub：添加仓库自定义指令](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) | 提供 `.github/copilot-instructions.md`；记录命令、项目约束与验证方法 | 入口差异另查支持矩阵，不声称所有 Copilot 功能支持完全相同 |
| [GitHub：自定义指令支持矩阵](https://docs.github.com/en/copilot/reference/custom-instructions-support) | 区分 Chat、CLI、cloud agent、code review 与 IDE 支持 | 本模板用生成的完整副本提高可移植性；这是本模板的工程选择 |
| [VS Code：Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) | 指令支持取决于 harness；链接不保证内容被包含；需核实加载 | 不把某入口的设置和优先级当作跨工具标准 |
| [Anthropic：Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) | 保持持久指令简短，给出可运行的验证方法，区分提示约定与强制执行 | 借鉴方法，不把 `CLAUDE.md` 或 Claude 专属配置当作 Codex/Copilot 共同入口 |

## GitHub 开源项目

| 项目 | 阅读入口与借鉴 | 未默认采用 |
| --- | --- | --- |
| [sammcj/agentic-coding](https://github.com/sammcj/agentic-coding) | README 中工具无关规则的组织、小步计划、交接与持续改进 | 作者个人的模型、订阅、插件建议和默认多代理工作方式 |
| [github/spec-kit](https://github.com/github/spec-kit) | README 中需求、计划、任务与可验证实现的衔接 | CLI、完整规格驱动流程及工具专属命令；小任务不强制走完整流程 |
| [coleam00/context-engineering-intro](https://github.com/coleam00/context-engineering-intro) | README 中任务要求、示例、参考资料与验证上下文的分离 | 固定文件大小、每次任务都生成大文档，以及效果倍数等宣传性结论 |

这些项目展示不同程度的 agentic coding 工作流。本模板选择较小的共同部分，适用于任意语言和应用类型；原项目的许可证不等同于本模板许可证，另行复用其文件时应核对原仓库许可。

## 第三方作者的一手实践

| 来源 | 借鉴 | 本模板的调整 |
| --- | --- | --- |
| [Simon Willison：First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/) | 先建立测试基线，利用测试理解仓库并验证修改 | 按风险选相关基线；纯文档与未初始化项目不伪造测试、不强制无意义全量运行 |
| [HumanLayer：Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) | 保持常驻规则精简，把详细背景分到可按需读取的文档 | 不采用“模型能遵循固定数量规则”之类数字阈值，也不要求固定行数 |

## GitHub 操作与 CI 依赖

- [将本地代码添加到 GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)：本地初始化、提交及推送的依据。
- [创建模板仓库](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository) 与 [从模板创建仓库](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)：模板开关与新项目复用方法的依据。
- [actions/checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1)：固定到 `3d3c42e5aac5ba805825da76410c181273ba90b1`，已通过上游 tag ref 核对。
- [actions/setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0)：固定到 `6d4fd22b20465ccc0f7354476588e8df7c9ca0e0`，已通过上游 tag ref 核对。

CI 使用只读仓库权限、不保留 checkout 凭证，只运行指令同步检查；不执行部署、不使用用户秘密。Actions 的远端运行结果需要上传后在实际仓库验证。

## 本模板自己的约定

以下是为这个可复用模板作出的选择，不应描述成所有官方文档都强制要求：

- 中文沟通、单一核心源、生成完整 Copilot 副本，并由 CI 检查一致性。
- 新运行时依赖与兼容性破坏先取得明确授权；本地可逆工作自动推进，已有授权不重复询问。
- 不自动执行 commit、push、PR、合并、部署或生产写入，除非任务已明确授权动作与目标。
- 用项目事实、命令、架构、任务和决策文档承载不同寿命的上下文。
- 不预设技术栈、模型 ID、覆盖率、文件行数或多代理流程。

这种组织方式的目标是让规则可迁移、可审查、可维护；不能凭规则文件本身保证安全、正确性或交付质量。
