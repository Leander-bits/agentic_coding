# 上传 GitHub 与创建新项目

以下流程由你在本地终端和 GitHub 网页执行。本次交付只准备模板文件，没有创建远端仓库或上传任何内容。

## 1. 上传前检查

需要 Git、GitHub 账号；维护规则副本时需要 Python 3.11+。下面使用 PowerShell 和 Git，不依赖 GitHub CLI。

在当前模板目录打开终端。这次交付所在位置是：

```powershell
Set-Location 'C:\Users\32609\Documents\Documents\agentic_coding'
git --version
python --version
python scripts/sync_instructions.py --check
```

换电脑或移动目录后，第一行改为实际路径。先阅读 `AGENTS.md`，按你的偏好修改；修改后运行同步脚本，再检查一次。

确认没有真实 `.env`、密钥、私人数据、缓存或不需要公开的文件。`.gitignore` 不是秘密扫描器，也不会自动移除已经被跟踪的秘密。

## 2. 初始化并提交到本地 Git

本模板没有附带 `.git` 历史。在仓库根目录运行：

```powershell
git init -b main
git status --short --untracked-files=all
git add .
git diff --cached --stat
git diff --cached
git commit -m "chore: initialize agentic coding template"
```

确认暂存差异后再执行最后一行。如果 Git 提示缺少身份，设置**这个仓库**的提交名和邮箱，再重新提交：

```powershell
git config user.name "你的提交显示名"
git config user.email "你的 GitHub 提交邮箱"
```

如果目录本来已在 Git 仓库中，先检查现有分支和 remote，跳过初始化，不覆盖原有配置。不要在未知仓库中直接套用重置历史的命令。

## 3. 在 GitHub 创建空仓库并推送

1. 在 GitHub 创建仓库，名称例如 `agentic-coding-template`。
2. 根据需要选择公开或私有。公开适合分享，私有也可以自己复用。
3. 创建时不要添加 README、`.gitignore` 或 License，这些文件本地已有。
4. 复制新仓库的 HTTPS 地址，替换下方 `YOUR_USERNAME` 和仓库名。

```powershell
git remote add origin https://github.com/YOUR_USERNAME/agentic-coding-template.git
git remote -v
git push -u origin main
```

按 Git 提示完成 GitHub 认证。不要把密码或令牌写进命令、remote URL 或提交文件。

如果提示 `origin already exists`，先执行 `git remote -v` 判断原因，不要直接删除或覆盖。如果远端并非空仓库而推送被拒绝，先检查两边历史，合并需要的内容，不使用 force push 绕过。

官方流程：[将本地代码添加到 GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)。

## 4. 设置为 GitHub Template repository

推送后，打开仓库：`Settings` → `General` → 勾选 `Template repository`。你需要有管理该仓库的权限。

然后查看 `Actions` 页，确认 `Template checks` 工作流的 `Instruction consistency` 检查结果。首次运行的远端结果需要上传后查看；本地检查通过不代表远端已经执行过。

如果希望检查失败时不能合并，另行在仓库 rulesets / branch protection 中配置门禁，并选择实际运行过的状态检查。这个模板不会自动配置你的远端仓库权限。

官方说明：[创建模板仓库](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository)。

## 5. 每次开始新项目

### 推荐：从模板创建，再 clone 新项目

1. 在模板仓库选择 `Use this template` → `Create a new repository`。
2. 填写新项目名和可见性，通常只需要默认分支。
3. clone **新项目仓库**，避免后续 push 到模板仓库。

```powershell
git clone https://github.com/YOUR_USERNAME/my-new-project.git
Set-Location my-new-project
git remote -v
```

基于模板生成的仓库有自己的初始历史，不是 fork。以后更新模板不会自动更新已经创建的项目。[GitHub 官方说明](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)。

### 也可以：直接 clone 模板，再更换推送目标

你希望直接 clone 时，可以保留模板历史，并把模板 remote 改名后添加新项目 remote：

```powershell
git clone https://github.com/YOUR_USERNAME/agentic-coding-template.git my-new-project
Set-Location my-new-project
git remote rename origin template
```

在 GitHub 创建名为 `my-new-project` 的**空仓库**，然后运行：

```powershell
git remote add origin https://github.com/YOUR_USERNAME/my-new-project.git
git remote -v
git push -u origin main
```

此方式会保留模板已有的提交历史。`template` 指向模板来源，`origin` 指向新项目；每次推送前确认目标，不要把业务代码推回模板。不需要删除 `.git`。

## 6. 初始化新项目内容

1. 至少填写 `docs/PROJECT.md` 的目标、第一版范围与验收标准。
2. 根据技术栈完善 `docs/DEVELOPMENT.md`，让代理执行真实命令并记录结果。
3. 按实际结构更新 `docs/ARCHITECTURE.md`；有长期取舍再写 `docs/DECISIONS.md`。
4. 把根 README 改成新项目介绍和启动说明。需要保留本模板指南时，先移到自己的文档目录，并更新链接。
5. 添加应用自己的 CI，调整 `.gitignore`、缩进等项目特例，检查新项目许可证与所复用内容的声明。
6. 新开 Codex 或 Copilot 会话，用 [README 的只读提示](../README.md) 验证规则和项目文档的读取情况。

核心规则发生变化时，运行同步脚本，将 `AGENTS.md` 和生成副本一起提交。
