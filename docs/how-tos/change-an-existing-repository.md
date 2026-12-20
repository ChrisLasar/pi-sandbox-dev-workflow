---
title: Change an existing repository
parent: How-to guides
nav_order: 2
---

# Change an existing repository with Pi

Pi works in a local `sbx` sandbox in clone mode. Your host checkout stays unchanged until you bring the changes over with Git. You review the changes in VS Code and push them to GitHub yourself.

Before you start, [set up your machine for Pi and `sbx`](./set-up-a-machine.md).

For an overview of the host, sandbox and GitHub repositories, see [why the workflow uses clone mode](../explanation/clone-mode.md).

## 1. Prepare the base branch

Open a terminal at the root of the Git repository on the host. Use `git status` to check that you are on the intended base branch, and update it if needed. The examples use `main`. If Pi needs any uncommitted changes as a starting point, commit them on the base branch before creating the sandbox.

## 2. Create the sandbox and start Pi

The global configuration applies automatically. If the project needs additional settings, copy the [project template](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) to `sbxenv.yaml` in the project root and add only what the project needs. See the [configuration reference](../reference/sandbox-configuration.md) for the available settings and kits.

Replace `<my-change>`, including the angle brackets, with your sandbox name in every command, for example `login-form`. Run the commands on the host from the project root **without a path argument**. An explicit path skips `~/.sbxenv.yaml`:

```bash
sbx env plan --name <my-change>
sbx env run --name <my-change>
```

Check the plan before approving it: it must show `clone: true`. Install project dependencies in the sandbox using the versions and lockfiles the project specifies.

Kit configuration and secrets are applied at creation time. To change them, use a new sandbox name or [fetch all needed commits to the host](#4-fetch-and-review-the-result-on-the-host) before recreating the sandbox.

`sbx env run` starts Pi directly. Use `/model` to pick a model **under the `openrouter` provider**. If the key is configured on the host, you do not need `/login`. Check the connection with a short prompt that contains no project data, such as “Reply only with OK.”

## 3. Make the change in the sandbox

Give Pi the goal and acceptance criteria. For example, add these instructions to your prompt:

> Create the Git branch `feat/<my-change>` from `main`. Make only the requested change, update the affected documentation, and run the relevant checks. Report what you checked and what remains unverified. Do not push to GitHub.

### Commit in the sandbox

Stay in the running Pi session. Ask Pi to commit for you or run Git yourself.

**Ask Pi:** Enter `/commit`. The [prompt template kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) expands it to the following instruction, or you can type it yourself:

> Check `git status` and the diff. Stage only the files for this change and commit them. Tell me the branch name and commit hash. Do not push to GitHub.

**Commit yourself:** Enter the following lines one at a time in Pi. The `!` prefix runs a command directly in the sandbox instead of sending it to the model. Check with `git status` that you are on `feat/<my-change>`. Replace `path/to/file` with the actual path and use `git diff --cached` before committing to check that only the intended changes are staged.

```text
!git status
!git diff
!git add -- path/to/file
!git diff --cached
!git commit -m "Describe the change briefly"
!git log -1 --oneline
```

The commit exists only in the sandbox clone for now. Bring it over to the host in the next step.

## 4. Fetch and review the result on the host

Keep the sandbox running. Fetch the branch from a terminal **on the host**, not in the sandbox:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change> sandbox-<my-change>/feat/<my-change>
```

The local branch must not already exist. `--no-track` prevents it from using the short-lived sandbox remote as its upstream. `git fetch` transfers only committed changes.

Compare the branch with `main` in VS Code (see below) and rerun the checks needed to validate the change.

### Compare the branch with `main` in VS Code

1. Open **Source Control** in VS Code and right-click the tip commit of `feat/<my-change>` in the **Source Control Graph**.
2. Choose **Compare with...** and select `main` (local branch) or `origin/main` (remote-tracking branch). If needed, run `git fetch origin` first to update the remote-tracking branch. This does not update local `main`.
3. The multi-file diff shows changes since the common ancestor (merge base). The comparison does not switch branches or change working files.

Avoid **Compare with Merge Base** here: VS Code infers the base from the branch's source and may compare with the sandbox remote instead of `main`.

## 5. Decide what to do after review

| What do you want to do? | Next step |
| --- | --- |
| Have Pi revise the change after a test or review. | [Revise the same branch](#revise-the-same-branch), even before the first push. |
| Send the finished change to GitHub. | [Push the feature branch](#push-the-feature-branch). |
| Have Pi build on a change already in local `main`. | [Continue from `main` in the same sandbox](#continue-from-main-in-the-same-sandbox). |
| Remove the sandbox. | [Clean up](#6-clean-up). |

### Revise the same branch

**In Pi:** Ask Pi to make the revisions on `feat/<my-change>` and commit as in step 3. Keep the sandbox running.

**On the host:** Use `git status` to check that the working tree is clean. Save any uncommitted changes first. The branch from step 4 already exists, so update it rather than creating it again:

```bash
git fetch sandbox-<my-change>
git switch feat/<my-change>
git merge --ff-only sandbox-<my-change>/feat/<my-change>
```

`fetch` gets the new commits, and `merge` updates the working files. Review and test the new version as in step 4. Repeat as needed or push the reviewed branch.

### Push the feature branch

**On the host:** Push the reviewed branch for the first time with:

```bash
git push -u origin feat/<my-change>
```

After that, `git push` is enough on this branch. Open a pull request if needed. If you do not expect more changes, [clean up](#6-clean-up).

### Continue from `main` in the same sandbox

After a merge on the host, Pi is still on the old branch. Fetch the host's local `main` into the sandbox first. This works without pushing or accessing GitHub from inside the sandbox.

**1. On the host: check the base branch**

Use `git status` to confirm that `main` is checked out and the working tree is clean. Use `git log -1 --oneline` to verify that it contains the commit you expect. If the pull request was merged on GitHub, update your local `main` first.

**2. In Pi: create a branch from the host's `main`**

Enter the commands one at a time in Pi. Use `!git status` to check that you are still on the previous feature branch. Save any uncommitted changes before continuing.

```text
!git fetch /run/sandbox/source main
```

Only if the fetch succeeds does `FETCH_HEAD` now refer to the host's `main`. Compare it with the current sandbox branch:

```text
!git diff FETCH_HEAD HEAD
```

Investigate unexpected differences so you do not leave out a needed change. Before the next fetch, create a new branch with an unused name:

```text
!git switch -c feat/<my-change>-follow-up FETCH_HEAD
```

The old branch stays intact. Even after a squash merge, the follow-up starts from the history of `main` rather than the old individual commits. Have Pi work and commit on the new branch. Keep the sandbox running.

**3. On the host: fetch and review the follow-up**

Repeat step 4 with the new branch. The sandbox name stays the same. From a clean working tree, run:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change>-follow-up sandbox-<my-change>/feat/<my-change>-follow-up
```

Compare the follow-up with `main` in VS Code and test it. If everything looks good, use the process your project requires:

- **Pull request:** Push with `git push -u origin feat/<my-change>-follow-up` and open a pull request. Use this option if direct pushes to `main` are blocked.
- **Merge directly into `main`:** Check that local `main` is up to date. Switch to it with `git switch main`, then run `git merge --ff-only feat/<my-change>-follow-up`. If the merge succeeds, test again and push it yourself with `git push origin main`.

### If `git merge --ff-only` fails

The target branch stays unchanged. Check whether new commits were made independently on the host, in the sandbox, or on GitHub. Decide how to integrate those changes before pushing.

## 6. Clean up

Once all the commits you need are on the host and you are done with the sandbox, stop it with `sbx stop <my-change>` and remove the environment with `sbx env rm --name <my-change>`. Run both commands from the project root without a path argument. This also removes the sandbox remote.

For more details, see the [Docker documentation on clone mode](https://docs.docker.com/ai/sandboxes/workflows/git/#clone-mode).

## Related tasks

- [Enable web search in Pi](./enable-web-search.md)
- [Open a web preview](./open-a-web-preview.md)
