---
title: Change an existing repository
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 1
---

# Change an existing repository with Pi

Have Pi commit a change in a local sandbox, then fetch it to the host for review. You decide what to push to GitHub. Before you start, [set up your machine for Pi and `sbx`](./set-up-a-machine.md) and [connect a model provider](./connect-a-model-provider.md).

## 1. Prepare the base branch

Open a host terminal at the repository root. Run `git status` and verify that you are on the intended base branch. These examples use `main`. Update it if needed and commit any changes Pi needs as a starting point. See [which host files the clone starts with](../explanation/clone-mode.md).

## 2. Create the sandbox and start Pi

If the project needs extra settings, copy the [project template](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) to `sbxenv.yaml` at the project root. Use the [configuration reference](../reference/sandbox-configuration.md) to choose what to add.

Replace `<my-change>`, including the angle brackets, with your sandbox name in every command, for example `login-form`. See the [suggested naming conventions](../reference/naming-conventions.md) for how the sandbox name, remote, and branch names relate. Run both commands on the host from the project root [without a path argument](../reference/sandbox-configuration.md#configuration-files):

```bash
sbx env plan --name <my-change>
sbx env run --name <my-change>
```

Run `sbx env run` only after the plan shows `clone: true` and the intended workspace path. Install project dependencies in the sandbox using the project's versions and lockfiles.

To use [changed kits or secrets](../reference/sandbox-configuration.md#configuration-files), create a new sandbox. See [Reuse or create a new sandbox](../explanation/sandbox-lifecycle.md#reuse-or-create-a-new-sandbox) for the options.

`sbx env run` starts Pi directly. Use `/model` to pick a model under your configured provider.

## 3. Make the change in the sandbox

Make sure the sandbox clone is on the intended branch before you commit. Choose either option:

- **Create and check out the branch yourself** in Pi before prompting, so Pi starts on the right branch:

  ```text
  !git switch -c feat/<my-change>
  !git branch --show-current
  ```

- **Ask Pi to create the branch** in your prompt, and check the active branch afterward with `!git branch --show-current` (or `!git status`).

For example, give Pi the goal, acceptance criteria, and branch instruction:

> Create the Git branch `feat/<my-change>` from `main`. Make only the requested change, update the affected documentation, and run the relevant checks. Report what you checked and what remains unverified. Do not push to GitHub.

### Commit in the sandbox

Stay in the running Pi session. Ask Pi to commit for you or run Git yourself.

If the `pi-prompts` kit is loaded, enter `/commit` to ask Pi to commit. The [prompt template](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) asks Pi to stage only the files for the change, commit, and report the branch and commit hash without pushing. Confirm that the reported branch name matches `feat/<my-change>` before fetching on the host.

To commit yourself, enter the following lines one at a time in Pi. The `!` prefix runs a command directly in the sandbox instead of sending it to the model. Check with `git status` that you are on `feat/<my-change>`. Replace `path/to/file` with the actual path and use `git diff --cached` before committing to check that only the intended changes are staged.

```text
!git status
!git diff
!git add -- path/to/file
!git diff --cached
!git commit -m "Describe the change briefly"
!git log -1 --oneline
```

Check that the commit is on `feat/<my-change>`. If you committed on a different branch, move the commit to `feat/<my-change>` or fetch the branch that holds the commit on the host. Leave Pi running for the host fetch.

## 4. Fetch and review the result on the host

Keep the sandbox running. Fetch the branch from a terminal **on the host**, not in the sandbox:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change> sandbox-<my-change>/feat/<my-change>
```

Use these commands for the first fetch of the feature branch. `--no-track` keeps the sandbox remote from becoming the branch's upstream. If the local branch already exists, [update it instead](#revise-the-same-branch).

### Compare the branch with `main`

With the feature branch checked out on the host, run:

```bash
git diff main...HEAD
```

The diff shows committed changes from the common ancestor of `main` and the feature branch to the feature branch tip. Review the diff and rerun the checks needed to validate the change.

## 5. Decide what to do after review

| Goal | Next step |
| --- | --- |
| Have Pi revise the change after a test or review. | [Revise the same branch](#revise-the-same-branch), even before the first push. |
| Send the finished change to GitHub. | [Push the feature branch](#push-the-feature-branch). |
| Remove the sandbox. | [Clean up](#6-clean-up). |

For the next change, [Reuse or create a new sandbox](../explanation/sandbox-lifecycle.md#reuse-or-create-a-new-sandbox) compares continuing in this sandbox with creating a new one.

### Revise the same branch

In Pi, check the active branch with `!git branch --show-current` and switch with `!git switch feat/<my-change>` if another branch is checked out. Make the revisions on `feat/<my-change>` and [commit them](#commit-in-the-sandbox). Keep the sandbox running.

On the host, use `git status` to check that the working tree is clean. Save any uncommitted changes first. The branch from step 4 already exists, so update it rather than creating it again:

```bash
git fetch sandbox-<my-change>
git switch feat/<my-change>
git merge --ff-only sandbox-<my-change>/feat/<my-change>
```

`fetch` gets the new commits, and `merge` updates the working files. Review and test the new version as in step 4. Repeat as needed or push the reviewed branch.

### Push the feature branch

On the host, push the reviewed branch for the first time with:

```bash
git push -u origin feat/<my-change>
```

After that, `git push` is enough on this branch. Open a pull request if needed. If you do not expect more changes, [clean up](#6-clean-up).

### `git merge --ff-only` fails

The target branch stays unchanged. Check whether new commits were made independently on the host, in the sandbox, or on GitHub. Decide how to integrate those changes before pushing.

## 6. Clean up

Check that a host branch contains every commit you want to keep. From the project root on the host, stop and remove the sandbox:

```bash
sbx stop <my-change>
sbx env rm --name <my-change>
```

See [what sandbox removal deletes](../explanation/clone-mode.md#sandbox-removal).

For more details, see the [Docker documentation on clone mode](https://docs.docker.com/sandboxes-cli/workflows/git/#clone-mode).

## Related tasks

- [Reuse a sandbox for a follow-up](./reuse-a-sandbox-for-a-follow-up.md)
- [Restart a sandbox and resume work](./restart-a-sandbox.md)
- [Review sandbox changes in VS Code](./review-sandbox-changes-in-vs-code.md)
- [Set up VS Code for sandbox review](./set-up-vs-code-for-sandbox-review.md)
- [Enable web search in Pi](./enable-web-search.md)
- [Open a web preview](./open-a-web-preview.md)
