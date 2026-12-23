---
title: Set up VS Code for sandbox review
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 5
---

# Set up VS Code for sandbox review

Copy the starter kit's example VS Code tasks and workspace settings into your project to fetch, update, inspect, and check clone-mode sandbox branches on the host. The tasks default to the [suggested naming conventions](../reference/naming-conventions.md), and every task runs in the **host** repository checked out in VS Code.

## Copy and adapt the example files

Copy [`.vscode/tasks.json`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/.vscode/tasks.json) and [`.vscode/settings.json`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/.vscode/settings.json) into the `.vscode/` folder of your host repository. If those files already exist in your project, merge the entries you want instead of overwriting them.

The example files assume `main` and `origin/main` as the base branch. If your repository uses a different default branch, adapt these two places:

- In `.vscode/tasks.json`, update `options` and `default` on the `baseRef` input.
- In `.vscode/settings.json`, update `git.branchProtection`.

To run your project's checks from the same task menu, add a task to the `tasks` array in `.vscode/tasks.json` and replace `<your-lint-and-test-command>` with your own command:

```json
{
  "label": "Sandbox review: Run project checks",
  "type": "shell",
  "command": "<your-lint-and-test-command>",
  "presentation": { "reveal": "always", "panel": "dedicated", "focus": true },
  "problemMatcher": []
}
```

## Task inputs

The tasks in `.vscode/tasks.json` prompt for up to three inputs:

| Input | Default | Value to enter |
| --- | --- | --- |
| `sandboxName` | Empty | The `<my-change>` slug from `sbx env run --name <my-change>`, for example `login-form`. |
| `featureBranch` | Empty | Leave empty for `feat/<sandboxName>`. For a follow-up or another prefix such as `feat/login-form-follow-up` or `fix/login-form`, enter the full branch name. |
| `baseRef` | `origin/main` | Choose `origin/main` or `main` as the comparison base. |

## Tasks defined in `.vscode/tasks.json`

| Task label | Purpose | Key behavior |
| --- | --- | --- |
| `Sandbox review: Assert clean host tree` | Guard branch switches and fast-forward merges. | Fails with `git status --short` when the host working tree has uncommitted changes. |
| `Sandbox review: Refresh refs` | Update remote-tracking refs before comparing. | Runs `git fetch origin` and `git fetch sandbox-<my-change>`. |
| `Sandbox review: Fetch and check out` | Fetch a new feature branch for the first review. | Runs `Assert clean host tree` and `Refresh refs`, creates the local branch with `--no-track`, and is the default build task. |
| `Sandbox review: Update branch (ff-only)` | Pull new sandbox commits onto an existing local branch. | Runs `Assert clean host tree` and `Refresh refs`, switches to the branch, and runs `git merge --ff-only`. |
| `Sandbox review: Diff summary against base` | Print the scope of the review in the terminal. | Lists `git log --oneline <baseRef>..HEAD` and `git diff --stat <baseRef>...HEAD`. |
| `Sandbox review: Check for unfetched sandbox commits` | Check before `sbx stop` or `sbx env rm`. | Fetches `sandbox-<my-change>` and lists commits present only in the sandbox branch. |

## Workspace settings in `.vscode/settings.json`

Drop any setting from `.vscode/settings.json` that your project does not need.

| Setting | Example value | Purpose |
| --- | --- | --- |
| `git.branchProtection` | `["main"]` | Warns before committing directly on the protected base branch. |
| `git.confirmSync` | `true` | Asks for confirmation before syncing (push and pull in one step). |
| `git.enableSmartCommit` | `false` | Requires staging files explicitly before committing. |
| `git.autofetch` | `false` | Keeps background fetches from changing refs during a review; the review tasks fetch explicitly. |
| `scm.defaultViewMode` | `"tree"` | Shows changed files as a tree in Source Control so files with identical names in different folders stay distinguishable. |
| `git.mergeEditor` | `true` | Opens the built-in merge editor when a fast-forward update fails and diverged histories need manual integration. |

Once the files are in place, follow [Review sandbox changes in VS Code](./review-sandbox-changes-in-vs-code.md).
