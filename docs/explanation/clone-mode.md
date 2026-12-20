---
title: Why the workflow uses clone mode
parent: Explanation
nav_order: 1
---

# Why the workflow uses clone mode

In clone mode, Pi works in a separate Git repository. Your host working tree stays untouched while Pi edits, and you choose which commits to bring back for review in VS Code. The host is where you decide what to push to GitHub.

In direct mode, the sandbox works in the host working tree. Edits appear there immediately, without a Git transfer. Use it for short-lived projects or experiments where you don't need a separate working tree.

## How the Git repositories fit together

```mermaid
sequenceDiagram
    actor User
    participant GitHub as GitHub (origin)
    participant Host as Host repository
    participant Sandbox as Sandbox clone

    Note over GitHub,Host: GitHub and the host repository already exist
    User->>Host: Prepare the base branch
    opt Update remote-tracking refs
        Host->>GitHub: git fetch origin
        GitHub-->>Host: Commits and remote-tracking refs
    end
    User->>Host: sbx env run --name <my-change>
    Host->>Sandbox: Create a sandbox and a separate clone
    Note over Host: sbx configures the sandbox remote
    User->>Sandbox: Give Pi the task
    Sandbox->>Sandbox: Edit and commit files
    User->>Host: git fetch sandbox-<my-change>
    Host->>Sandbox: Fetch commits and branch refs
    Sandbox-->>Host: Committed changes
    User->>Host: git switch: check out a local branch
    User->>Host: Review changes and run git push
    Host->>GitHub: Push the branch
    User->>Host: sbx stop and sbx env rm
    Host->>Sandbox: Remove the sandbox and its clone
    Note over Host: The sandbox remote is removed; the local branch stays
    Note over GitHub: The pushed branch stays
```

- **GitHub and host:** The GitHub repository and your host repository exist independently of the sandbox. Both survive sandbox removal. `origin` usually points to the GitHub repository; it is a remote configuration, not another local copy. `git fetch origin` updates remote-tracking refs without updating your local `main` branch.
- **Sandbox:** On first launch, `sbx env run` creates a separate clone of the host repository. Pi edits and commits there. Changes are not automatically synced between the host and sandbox. Restarting an existing sandbox reuses its clone. The clone inherits network remotes such as `origin` by default, but in this workflow you push only from the host.
- **Sandbox remote:** On creation, `sbx` configures `sandbox-<my-change>` in the host repository. This remote points to the clone; it is not another working directory. `git fetch` transfers commits and updates remote-tracking refs without changing files in the host working tree. `git switch -c` creates and checks out the local branch. Only `git push` sends the branch to GitHub.
- **Cleanup:** `sbx stop` stops the sandbox without deleting its clone. The sandbox remote is unavailable until you restart the sandbox. `sbx env rm` removes the sandbox, clone, and sandbox remote. First make sure all commits you need are on a local branch: commits that exist only in the sandbox and uncommitted changes are lost when you remove it. The host branch and commits pushed to GitHub are unaffected.

**Important:** Uncommitted host changes are not copied into the clone. However, the host repository is also mounted read-only at `/run/sandbox/source`, where the sandbox can read uncommitted files. The clone is not a Git worktree linked to the host repository.

## Where the work runs

The OpenRouter model runs remotely. Local resources go mainly to the sandbox, VS Code, and builds or tests. If memory pressure stays high, stop unused sandboxes before changing a new sandbox's [CPU and memory settings](../reference/sandbox-configuration.md#project-overrides).

For the commands to fetch, review, and remove a sandbox, see [Change an existing repository](../how-tos/change-an-existing-repository.md).
