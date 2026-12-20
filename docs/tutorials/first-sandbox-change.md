---
title: Make your first change with Pi
parent: Tutorials
nav_order: 1
---

# Make your first change with Pi

In this exercise, you'll ask Pi to edit a file in a sandbox and bring the resulting commit back to your machine. You'll use a throwaway Git repository, so you don't need a real project or a GitHub remote. Before you start, [set up your machine for Pi and Docker Sandboxes](../how-tos/set-up-a-machine.md).

## 1. Create a practice repository

On the host, start in a directory outside any existing repository. Create a new directory and commit a one-line file:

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

The plan should show `clone: true` and point at your practice repository. Then start Pi:

```bash
sbx env run --name pi-first-change
```

Review the approval prompts before continuing. In Pi, use `/model` to choose a model under `openrouter`. The next prompt uses the configured provider and may incur charges.

## 3. Ask Pi to make the change

Send Pi this prompt:

> Create a branch named `practice`. Add the sentence “This edit was made in a sandbox.” below the heading in `README.md`. Show me the diff, but don't commit or push yet.

Check that the diff only adds the requested sentence. Then enter `/commit` in Pi to commit the change. Pi should report the branch `practice` and the commit hash. Leave Pi running so you can fetch the commit.

## 4. Bring the commit back to the host

Open a second host terminal and go to the root of the practice repository you created in step 1. Check that the host still has the original file, then fetch Pi's branch:

```bash
git show HEAD:README.md
git fetch sandbox-pi-first-change
git switch --no-track -c practice sandbox-pi-first-change/practice
git show HEAD:README.md
```

The first `git show` should print only the heading. The second should also show “This edit was made in a sandbox.” You now have Pi's commit on a local branch without having pushed anything to GitHub.

## 5. Remove the practice sandbox

Exit Pi. In a host terminal at the root of the practice repository, run:

```bash
sbx stop pi-first-change
sbx env rm --name pi-first-change
git log -1 --oneline
```

Your commit should still be the latest commit on the local `practice` branch. You can keep the practice repository or delete it once you're done.

Next, try [changing an existing repository](../how-tos/change-an-existing-repository.md), or read [how clone mode keeps the repositories separate](../explanation/clone-mode.md).
