# Agentic Coding 通用项目模板

给 Codex 与 GitHub Copilot 共用的基础规则、质量标准和操作边界。面向个人开发、vibe coding 与逐步成长的项目，不绑定语言、框架或应用类型。

你只维护一份 [AGENTS.md](AGENTS.md)，脚本生成 Copilot 的入口。新项目把业务背景、命令和架构填进对应文档，再开始开发。

**第一次使用：**阅读本页，填写 [项目背景](docs/PROJECT.md) 和 [开发命令](docs/DEVELOPMENT.md)。上传步骤见 [GitHub 使用指南](docs/GITHUB.md)。

## 这套模板约定什么

- **做事方式：**先理解上下文，按规模规划，做最小完整改动，验证后交付。
- **质量底线：**不猜接口，不伪造集成，不吞错误，不把未运行的测试报告为通过。
- **操作边界：**本地可逆工作自动推进；依赖与兼容性决策、远端写入、部署、破坏性操作需要对应授权；已有授权不反复确认。
- **上下文管理：**通用规则、项目事实、任务验收和架构决策各有明确位置。

这是给代理的工作约定。真正阻止越权要靠客户端权限、沙箱、凭证权限、CI 和分支保护。`.gitignore` 只影响 Git 跟踪，不限制代理读文件。

## 仓库结构

```text
.
├── AGENTS.md                         # 核心规则：唯一维护源
├── README.md                         # 模板使用、填写位置、兼容性
├── LICENSE                           # 模板采用 MIT
├── .editorconfig                     # UTF-8、换行与基础缩进
├── .gitattributes                     # 跨平台换行约定
├── .gitignore                        # 本地密钥、缓存和生成文件
├── .github/
│   ├── copilot-instructions.md       # 从 AGENTS.md 生成，提交到 Git
│   ├── pull_request_template.md       # 交付与验证记录
│   └── workflows/template-checks.yml # 只检查两份核心指令是否一致
├── scripts/sync_instructions.py      # 同步与只读检查，无第三方 Python 依赖
└── docs/
    ├── PROJECT.md                    # 项目目标、范围、技术栈与边界
    ├── DEVELOPMENT.md                # 真实安装、运行、测试、构建命令
    ├── ARCHITECTURE.md               # 目录职责、数据流、接口和结构约束
    ├── WORKFLOW.md                   # 需求 → 实现 → 验证 → 交接
    ├── TASK_TEMPLATE.md              # 复杂功能或缺陷任务的可复制格式
    ├── DECISIONS.md                  # 重要决策及其原因
    ├── GITHUB.md                     # 上传、创建模板、用于新项目
    └── REFERENCES.md                 # 官方、开源及第三方来源与取舍
```

这里没有预建 `src/`、`tests/`、数据库或包管理配置。确定技术栈后再采用对应生态的惯用结构；文档、脚本、库、桌面应用也可以使用本模板。

## 新项目先填哪些文件

| 信息 | 放在哪里 | 何时需要 |
| --- | --- | --- |
| 为谁做、解决什么、第一版做什么和不做什么 | `docs/PROJECT.md` | 开始开发前 |
| 技术栈、运行平台、外部服务、数据敏感度 | `docs/PROJECT.md` | 确定后填写；未知项保留为未知 |
| 安装、启动、单项测试、完整测试、静态检查、构建 | `docs/DEVELOPMENT.md` | 建立工具链时，记录实际执行结果 |
| 项目介绍和最短启动方式 | 新项目的 `README.md` | 项目初始化后替换模板介绍 |
| 目录职责、模块边界、数据流、接口约束 | `docs/ARCHITECTURE.md` | 出现实际结构时 |
| 功能验收、缺陷复现、当前进展 | 复制 `docs/TASK_TEMPLATE.md` 到 `docs/tasks/具体任务.md` | 跨多步或跨会话任务；小任务可直接写在对话里 |
| 为什么选某个数据库、依赖或兼容性方案 | `docs/DECISIONS.md` | 有长期影响的取舍时 |
| 所有项目都希望遵循的工作规则 | `AGENTS.md`，再运行同步脚本 | 需要改变模板基线时 |
| 某目录特有的命名、测试或安全约束 | 对应目录的 `AGENTS.md` | 确实存在局部差异时；加载方式见下文 |

不必为启动一个小项目把所有表格填满。至少确认目标、范围、一个可检查的结果，以及下一步是否涉及真实数据或外部写入。

### 可以直接给代理的初始化提示

```text
请先读取 AGENTS.md、docs/PROJECT.md 和 docs/DEVELOPMENT.md。
我要做：[描述目标、用户、第一版范围、平台和偏好]。
先检查仓库；仅对影响需求或授权的缺失信息提问。
把已确认事实和建议方案区分开，补齐项目文档，给出最小实现与验收条件，
然后完成已授权的本地实现和验证。未知命令不要编造。
涉及新增运行时依赖等规则规定的动作时，先准备具体方案供我确认。
```

### 一次普通任务的提示

```text
请按照仓库规则完成：[具体任务]。
验收条件：[可以观察或测试的结果]。
本次不做：[明确排除项]。
授权范围：[例如仅本地编辑和测试，不涉及远端或生产环境]。
先检查相关实现与测试；完成后报告实际验证结果和未验证项。
```

## Codex 与 Copilot 怎么共用

规则文件由**客户端/代理运行环境**发现和加载，并非由模型名称决定。本模板不固定模型 ID，也不假设两个产品提供完全相同的模型选项；你可以在各自客户端选择可用模型。

| 使用入口 | 本模板提供的入口 | 使用注意 |
| --- | --- | --- |
| Codex CLI / IDE 等支持仓库指令的入口 | 根目录 `AGENTS.md` | 从仓库根目录开始；留意个人全局规则或 `AGENTS.override.md` 是否覆盖它 |
| Copilot Chat、CLI、cloud agent 等支持仓库级指令的入口 | `.github/copilot-instructions.md` | 不同 IDE、功能和版本支持范围不同；部分入口还会加载 `AGENTS.md`，两份应保持相同 |
| Copilot code review | `.github/copilot-instructions.md` | 确认该入口启用自定义指令；审查与编码不是同一种执行能力 |
| 自动补全、没有文件读取工具的聊天入口 | 不保证完整支持 | 手动附加必要文件；无法读到的项目文档不会因链接而自动生效 |

以上依据 [Codex 的发现规则](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[GitHub 的支持矩阵](https://docs.github.com/en/copilot/reference/custom-instructions-support) 和 [VS Code 的指令引用说明](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)。核对日期：2026-11-18。客户端行为可能变化，升级后做一次下面的检查。

### 验证规则确实被使用

新建会话，让代理完成一个只读检查：

```text
请列出本次实际加载的仓库指令文件，并读取 docs/PROJECT.md 和
docs/DEVELOPMENT.md，说明项目当前状态、哪些命令已定义、哪些动作需要授权。
不要改文件，也不要执行安装或联网操作。未实际读取的文件请明确标注。
```

在客户端可用的指令引用、诊断或工具调用记录里核实读取情况；代理口头说“已遵守”不是加载证据。检查它能否正确区分本模板与真实应用，并在后续一个小任务中观察是否运行了相关验证。修改规则后新开会话再验证。

### 为什么保留两份核心规则

只在 Copilot 文件里写“请读取 AGENTS.md”依赖客户端是否展开引用，以及代理是否真的去读。这里直接提交完整生成副本，减少入口差异；不使用符号链接，方便 Windows 和 GitHub 上使用。两份被同时加载时含义相同，不建立互相覆盖的两套约定。

编辑后在仓库根目录运行：

```powershell
python scripts/sync_instructions.py
python scripts/sync_instructions.py --check
```

需要 Python 3.11+，仅用于模板维护，不要求你的应用使用 Python。macOS/Linux 若命令名为 `python3`，相应替换。两份文件一起提交；CI 的 `Instruction consistency` 检查不一致时失败。

CI 目前**只验证核心规则同步**，没有应用测试，也没有检查所有 Markdown 链接、密钥或授权行为。新项目必须添加自己的测试、构建与检查，见 [开发指南](docs/DEVELOPMENT.md)。

### 目录规则与工具专属扩展

先在 `docs/ARCHITECTURE.md` 记录局部约束；需要经常使用时，再在实际目录内加简短 `AGENTS.md`。根规则已要求代理修改前检查适用的目录规则。

- Codex 的自动发现链与会话工作目录有关。使用局部规则时，从相应目录启动会话，或在任务中明确要求读取该文件；不要假设从根目录启动就自动注入所有子目录规则。
- Copilot 的嵌套规则支持依入口而定。如果另加 `.github/instructions/*.instructions.md`，写清 `applyTo` 范围；Codex 不保证读取这种工具专属格式。需要共用的约束仍放入项目文档或相应 `AGENTS.md`，避免两边内容冲突。
- 不默认创建 `CLAUDE.md`、skills、自定义 agents、MCP 或客户端权限配置。将来需要时再添加；本模板参考 Claude 的实践，但目标运行工具是 Codex/Copilot。

不要假设所有客户端存在统一的指令优先级。让同一项目的规则保持一致，出现矛盾就修正规则来源；涉及需求或授权的歧义应向用户澄清。[加载与合并差异见 VS Code 官方参考](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)。

## 授权边界示例

| 请求 | 默认可以推进 | 需要明确授权的部分 |
| --- | --- | --- |
| “修复这个按钮” | 本地代码、测试、页面检查 | 发布到真实网站 |
| “实现这个功能” | 使用现有技术栈与依赖完成本地改动 | 新增运行时依赖、破坏兼容性的接口变更 |
| “准备迁移方案” | 迁移脚本、测试库验证、恢复方案 | 删除真实数据或执行生产迁移 |
| “做好代码交给我” | 本地实现、验证、差异审查 | commit、push、创建 PR 或合并 |
| “把这个分支推到我指定的仓库并开 PR” | 完成检查后执行授权目标的推送与 PR | 合并 PR、部署或写入别的目标 |

可以在任务里直接给足授权，不必每一步都确认。高影响动作仍应明确目标、范围和恢复办法；权限设置也必须允许该动作。

## 维护这个模板

只把跨任务反复需要、能执行和验证的约定留在 `AGENTS.md`。不要把一次排错记录、长篇教程或尚未确认的偏好持续堆进去。项目文档随代码更新，长期取舍写入决策记录。

模板采用 [MIT 许可证](LICENSE)。新项目可以为你自己的新增内容选择合适许可证；保留所复用模板内容的 MIT 声明，第三方代码按其自身许可处理。

参考了官方文档、`sammcj/agentic-coding`、GitHub Spec Kit、Context Engineering Intro，以及作者的一手实践文章；具体采用与舍弃的内容见 [来源与设计说明](docs/REFERENCES.md)。
