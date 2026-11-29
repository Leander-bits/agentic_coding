# Upload and reuse the template

AI maintains the docs. Uploading requires your explicit permission. You may still need to sign in, create credentials, or confirm a step in your browser.

## Upload the template

Create an empty GitHub repo. Leave the README, license, and `.gitignore` options off. You can then send this prompt to the agent.

```text
Please upload this template to [exact repository URL] on [target branch].
I allow you to check the local state, stage and commit the template changes,
configure that remote, and push to the specified branch.
First check rule consistency, doc links, the diff, and sensitive data.
Keep existing changes and history. Reuse the existing Git repo if present.
Leave unknown remotes alone and avoid force pushes.
If I need to sign in or act in the browser, give me the exact steps.
```

To do it yourself, review the diff before running the commands below and use your actual repo URL. Skip setup steps for any repo or remote that already exists.

```powershell
git init -b main
git status --short
git add .
git diff --cached
git commit -m "chore: update agentic coding template"
git remote add origin https://github.com/YOUR_USERNAME/agentic-coding-template.git
git remote -v
git push -u origin main
```

If Git asks for your identity, set your actual name and commit email for this repo. Follow the sign-in prompts and keep tokens out of commands, URLs, and files. If the remote repo has content or the remote already exists, check why before proceeding.

After pushing, open `Settings → General` and enable `Template repository`. Check rule consistency in `Actions`. Use rulesets or branch protection if failed checks should block a merge.

## Start a new project

In the template repo, choose `Use this template → Create a new repository`. Then clone the new repo.

```powershell
git clone https://github.com/YOUR_USERNAME/my-project.git
Set-Location my-project
git remote -v
```

You can also clone the template into a new directory, rename its `origin` to `template`, create an empty repo for the new project, and add the new repo as `origin`. This keeps the template's history. Check the target before pushing and keep the existing `.git` directory and history.

Start with the [step-by-step prompts](PROMPTS.md) and let AI update the code and docs from your requirements. Template updates do not automatically reach existing projects.

See the GitHub guides for [uploading local code](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github), [creating a template repo](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-template-repository), and [creating a repo from a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).
