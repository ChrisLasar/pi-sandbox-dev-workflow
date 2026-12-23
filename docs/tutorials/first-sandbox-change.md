---
title: Make your first change with Pi
parent: Tutorials
nav_order: 1
---

# Make your first change with Pi

By the end of this exercise, you will have fetched a commit from Pi's sandbox and verified the edit in your host repository. You will use a disposable repository with no GitHub remote.

Before you start, [set up your machine for Pi and Docker Sandboxes](../how-tos/set-up-a-machine.md) and [connect a model provider](../how-tos/connect-a-model-provider.md).

## 1. Create a practice repository

On the host, start outside any existing Git repository. Create a practice repository and commit a README:

```bash
mkdir pi-first-change
cd pi-first-change
git init -b main
printf '# Practice project\n' > README.md
git add README.md
git -c user.name=Tutorial -c user.email=tutorial@example.invalid commit -m "Create practice project"
```

## 2. Start Pi in a clone

In that same host terminal, preview the sandbox configuration:

```bash
sbx env plan --name pi-first-change
```

Check that the plan shows `clone: true` and points to `pi-first-change` as the workspace. If both match, start Pi:

```bash
sbx env run --name pi-first-change
```

Review the approval prompts before continuing. In Pi, use `/model` to choose a model under your configured provider. The next prompt uses the configured provider and may incur charges.

## 3. Ask Pi to make the change

Send Pi this prompt. It uses the [suggested naming conventions](../reference/naming-conventions.md) for the sandbox name and feature branch:

> Create a branch named `feat/pi-first-change`. Add the sentence “This edit was made in a sandbox.” below the heading in `README.md`. Show me the diff, but don't commit or push yet.

Check that the diff adds only the requested sentence. If the `pi-prompts` kit is loaded, enter `/commit` in Pi and keep the reported commit hash for comparison. Otherwise, ask Pi to commit the change. Leave Pi running so the host can fetch the commit.

## 4. Bring the commit back to the host

Open a second host terminal and go to the root of the practice repository you created in step 1. The host still has the original commit. Fetch Pi's branch and compare what Git prints before and after switching branches:

```bash
git show HEAD:README.md
git fetch sandbox-pi-first-change
git switch --no-track -c feat/pi-first-change sandbox-pi-first-change/feat/pi-first-change
git show HEAD:README.md
git rev-parse HEAD
```

The first `git show` should print only the heading. The second should also show “This edit was made in a sandbox.” Check that `git rev-parse HEAD` prints the commit Pi reported.

## 5. Remove the practice sandbox

Exit Pi. In a host terminal at the root of the practice repository, run:

```bash
sbx stop pi-first-change
sbx env rm --name pi-first-change
git log -1 --oneline
```

Your commit should still be the latest commit on the local `feat/pi-first-change` branch. You can keep the practice repository or delete it once you're done.

Next, try [changing an existing repository](../how-tos/change-an-existing-repository.md), or read [how clone mode keeps the repositories separate](../explanation/clone-mode.md).
