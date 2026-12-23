---
title: Why the workflow uses clone mode
parent: Explanation
nav_order: 2
---

# Why the workflow uses clone mode

Clone mode gives Pi a separate Git repository so you can decide which commits to bring back to the host for review. The [example configuration](../reference/sandbox-configuration.md#configuration-files) selects clone mode for regular project work.

Direct mode lets the sandbox edit the host working tree immediately. Use it for short-lived projects or experiments where you want to see edits without fetching commits.

## Git repositories and remotes

The host repository, the sandbox clone, and GitHub are separate repositories. `origin` usually points to GitHub. The `sandbox-<my-change>` remote that `sbx` adds on the host points to the sandbox clone. See [naming conventions](../reference/naming-conventions.md) for the sandbox, remote, and branch names used across the guides.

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
    Note over Host: The sandbox remote is removed and the local branch stays
    Note over GitHub: The pushed branch stays
```

Fetching from a remote brings in commits and updates remote-tracking refs. It leaves the checked-out branch and working files unchanged. On the host, you can then check out the fetched commits on a local branch and review them before pushing.

## Host files and later changes

The clone starts from committed history and has its own working tree. Uncommitted host changes stay out of that working tree, but the sandbox can still read them through the read-only mount at `/run/sandbox/source`. Clone mode separates edits while keeping host files readable through `/run/sandbox/source`.

Changes made after creation do not sync automatically. Restarting the sandbox reuses its existing clone. To start a follow-up from an updated host branch, [fetch it from the read-only mount](../how-tos/reuse-a-sandbox-for-a-follow-up.md). For the states a sandbox moves through and when to restart or replace it, see [Sandbox lifecycle](./sandbox-lifecycle.md).

## Sandbox removal

`sbx stop` keeps the clone but makes its remote unavailable until the sandbox restarts. `sbx env rm` deletes the sandbox and its clone and removes the sandbox remote from the host repository. The host and GitHub branches stay in place.

Keep needed commits on a host branch before removing the sandbox. Removal discards commits that exist only in the clone and any uncommitted sandbox edits. See the [Docker clone mode documentation](https://docs.docker.com/sandboxes-cli/workflows/git/#clone-mode) for the repository lifecycle.

## Where the work runs

Your configured model provider handles model requests remotely, while the sandbox uses local CPU and memory for commands such as builds and tests. The [project override settings](../reference/sandbox-configuration.md#project-overrides) control the resources assigned to the sandbox.

For the commands to fetch, review, and remove a sandbox, see [Change an existing repository](../how-tos/change-an-existing-repository.md).
