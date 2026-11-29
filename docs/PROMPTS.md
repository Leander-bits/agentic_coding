# Project prompts for AI

For a new project, start with step 1. Copy one prompt per round and replace the text in brackets. If the project already runs, choose a prompt to connect a service, make a change, or fix a bug.

Each prompt is available in English and Chinese. The AI accepts either language and writes the related project files in English.

Before ending each round, the AI runs the checks that fit the work and reports the results. Review requirements and plans against the examples. When code changes, run the affected workflows and tests. You can repeat the checks using the steps the AI provides.

## Step 1. Describe what to build

**English**

```text
I want to build [tool or app] to solve [problem] for [target users].
For example, when a user [enters something or takes an action], they should see [result].
The first version includes [must-have features]. This task leaves out [items outside the scope].

Read AGENTS.md and the existing project docs first. Write the confirmed requirements in English in docs/PROJECT.md.
Explain why any key open question matters. Mark other unknowns as pending.
Before ending this round, check that the requirements name clear expected results. Tell me what you found.
```

**Chinese**

```text
我想做[工具或应用]，为[目标用户]解决[问题]。
例如，当用户[输入内容或执行操作]时，应该看到[结果]。
第一版包含[必须做的事]。本次排除[范围之外的事]。

请先读 AGENTS.md 和现有项目文档。把已确认的需求用英文写入 docs/PROJECT.md。
如果有关键问题，请说明它会影响什么。其余未定项标为待定。
这轮结束前，核对需求是否有明确的预期结果，并告诉我核对结果。
```

## Step 2. Pick an approach

**English**

```text
Use docs/PROJECT.md to recommend the best approach for this project that will also be easy to change and maintain.
Name the languages and tools, where the user starts, what happens to the input, and what the user gets back.
List any new dependencies and what they do. If Python fits the project, say whether one file is enough.
Record the proposed approach, file roles, and key trade-offs in English in docs/ARCHITECTURE.md. Mark the plan as pending approval.
Before ending this round, check the plan against each example from step 1 and tell me what is missing.
Wait for my approval before installing new dependencies or writing the implementation.
```

**Chinese**

```text
请根据 docs/PROJECT.md，推荐最适合这个项目、以后也容易修改和维护的做法。
告诉我用哪些语言和工具，用户从哪里开始操作，输入会经过哪些步骤，最后得到什么。
列出需要新装的依赖和用途。如果适合用 Python，请说明一个文件是否够用。
把推荐方案、文件分工和关键取舍用英文写入 docs/ARCHITECTURE.md，标为待确认。
这轮结束前，沿着第 1 步的例子逐条检查方案能否得到预期结果，并告诉我缺什么。
等我确认方案后再安装新依赖和写实现。
```

## Step 3. Build and show the working feature

**English**

```text
I approve the approach you recommended. You may install the listed local project dependencies and develop and test locally.
Implement each agreed core workflow for the first version. From the normal entry point, it must accept input, process it, and return the expected result.
For a complex task, share the full plan and the acceptance criteria for each part first. In chat, report which parts are done, in progress, not started, or blocked whenever a part starts or ends, the plan changes, or you hit a blocker. Update the task record too.

Before ending this round, run each core workflow through the entry point I will use. Show the command or steps, sample input, and actual output. Check the output structure and content, then run the related tests.
Tell me what you built, how I can reproduce it, and which checks passed, failed, or did not run.
If a core workflow does not pass, mark it as incomplete, explain why and what is needed to continue, and finish other work you can do.
Document how to start, use, and verify the project in docs/DEVELOPMENT.md. Update the related architecture notes, task records, and README.md in English.
```

**Chinese**

```text
我确认采用你上一轮推荐的方案，授权安装方案明确列出的项目本地依赖，并进行本地开发和测试。
请实现第一版约定的每条核心流程，让它们都能从正常入口接收输入、处理数据并给出预期结果。
复杂任务必须先在对话中列出完整计划和每部分的验收条件。每开始或完成一部分、计划变动或遇到阻碍时，主动告诉我哪些已完成、正在做、还没开始或受阻，并更新任务记录。

这轮结束前，请从我实际会用的入口逐条跑通核心流程。给出命令或操作步骤、样例输入和实际输出，核对结果的结构与内容，再跑相关测试。
告诉我本轮实现了什么、我怎么复现、哪些检查通过、失败或未执行。
核心流程未跑通时，标明未完成、原因和继续所需的条件，先完成其余能做的工作。
把启动、操作和验证方法用英文写入 docs/DEVELOPMENT.md，并用英文更新相关架构说明、任务记录和 README.md。
```

## When needed. Connect a live service

**English**

```text
I want to connect [service name]. An existing .env defines [environment variable names].
Check the service's official docs and list what we need. For each item, say what it is for, whether it is required, how to get or set it, who supplies it, and what is missing.

- List the account or project, test environment, features to enable, and permissions needed.
- Give the API URL, version, resource ID, or model as needed. Include the sign-in callback URL if needed.
- Explain how to sign in, which environment variables to set, where to get credentials, and where to store them.
  Provide an .env.example with no real secrets and explain how to set it up safely.
- Explain which test data and resources you will use and whether the work could incur costs or write to an external system.

Complete the implementation and setup docs you can within the current permission. If something is missing, say what step it blocks. Write the related files in English.
Before ending this round, run the workflow with a local mock or an approved test environment. Report what you verified and what remains.
If you only ran a mock, mark the live integration as pending verification.
Get explicit permission for paid calls, sending real messages, or production access or writes.
```

**Chinese**

```text
我要接入真实的[服务名称]。现有的 .env 已设置[环境变量名]。
请核对该服务的官方文档，再列出接入所需的东西。对每项说明用途、是否必需、怎么取得或配置、由谁准备，以及还缺什么。

- 列出需要的账号或项目、测试环境、要开通的功能和权限。
- 按需提供接口地址、版本、资源 ID 或模型。需要登录回调时给出回调地址。
- 说明认证方式、要设置的环境变量名、在哪里获取凭证，以及凭证存放位置。
  提供没有真实密钥的 .env.example，并说明怎么安全配置。
- 说明会用哪些测试数据、操作哪个资源，以及是否可能产生费用或外部写入。

先完成当前授权范围内能做的实现和配置说明。缺项时告诉我它卡住了哪一步。相关文件用英文写。
这轮结束前，用本地模拟服务或已获授权的测试环境跑一遍，报告已验证和待验证的内容。
只跑了模拟服务时，把真实接入标为待验证。
付费调用、真实发送、生产访问或写入需要明确授权。
```

## Next changes. Adjust details, add a feature, or clean up code

**English**

```text
I want to [adjust a detail, add a feature, or clean up code] in [page, feature, or file].
It now [current behavior]. I want [expected behavior]. Keep [existing behavior or interface].
For example, when I [take an action or enter a sample], I should get [expected result].
For a code cleanup, make [hard-to-read or repeated code] easier to read and keep its public behavior.

Check the current code and tests, then make the smallest change that meets the request.
Before ending this round, try the example and check the related existing features. Tell me what changed, how to reproduce it, the actual result, and what you could not verify. Update the affected docs in English.
```

**Chinese**

```text
这次我想[调整细节、增加功能或整理代码]，涉及[页面、功能或文件]。
目前是[当前表现]，我期望[目标表现]，要保留[原有行为或接口]。
例如，我[执行操作或输入样例]后，应该得到[预期结果]。
如果是整理代码，请让[难懂或重复的部分]更好读，并保持对外行为。

先看现有实现和测试，再完成满足要求的最小改动。
这轮结束前，实际试一次上面的例子，并检查相关旧功能。告诉我改了什么、怎么复现、实际结果和未验证项。用英文更新受影响的文档。
```

## Bugs. Reproduce and fix the problem

**English**

```text
I ran [action or command] in [environment]. I expected [expected result], but got [actual result].

Try to reproduce the bug. Find the cause and fix it. If an automated test can reproduce it, add a test that catches the bug.
Before ending this round, repeat the original steps and check the affected features. Tell me the cause, the fix, the steps you ran, and what remains unverified. Update the related docs in English.
```

**Chinese**

```text
我在[运行环境]执行了[操作或命令]。我预期[预期结果]，实际却得到[实际结果]。

请先尝试复现，再找到原因并修复。能用自动测试复现时，加一个能捕捉这个问题的测试。
这轮结束前，用原步骤再试一次，并检查受影响的功能。告诉我原因、修复结果、实际运行过的步骤和仍待验证的部分，并用英文更新相关文档。
```

See the [GitHub guide](GITHUB.md) for uploading and publishing.
