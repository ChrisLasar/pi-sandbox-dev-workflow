---
title: Restart a sandbox and resume work
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 3
---

# Restart a sandbox and resume work

Start a sandbox that you stopped or left earlier, open the Pi session from before, and check whether the host's `main` moved in the meantime. The sandbox keeps its clone, so you continue on the branch you left. Replace `<my-change>`, including the angle brackets, with the existing sandbox name, using the [suggested naming conventions](../reference/naming-conventions.md).

To use changed kits, secrets, or other configuration, create a new sandbox. See [Reuse or create a new sandbox](../explanation/sandbox-lifecycle.md#reuse-or-create-a-new-sandbox) for the choice.

## 1. On the host: start the sandbox

From the project root, run the command that created the sandbox:

```bash
sbx env run --name <my-change>
```

If the sandbox already exists, `sbx` starts it and attaches to it without provisioning it again. Pi starts in the sandbox clone.

## 2. In Pi: open the previous session

To continue the earlier conversation, open the stored session and pick it from the list:

```text
/resume
```

The list shows the sessions stored for the current directory. Press `Tab` to include sessions from other directories. To start over with a clean context instead, skip this step and give Pi the branch and the goal in the first prompt.

Then check the state of the clone:

```text
!git status
!git log -1 --oneline
```

`git status` shows the current branch and any uncommitted edits that survived the stop. Confirm that it matches the branch you intend to continue on (or run `!git switch <branch>` first) before prompting Pi.

## 3. In Pi: compare with the host's `main`

The clone keeps the state of the host repository from its creation. To check whether the host's `main` gained commits since your branch started, fetch it from the read-only host mount and list the commits your branch lacks:

```text
!git fetch /run/sandbox/source main
!git log --oneline HEAD..FETCH_HEAD
```

An empty list means your branch contains every commit of the host's `main`. Continue on the same branch or [revise it](./change-an-existing-repository.md#revise-the-same-branch).

A list of commits means the host's `main` moved. If your next change builds on those commits, create the follow-up branch from `FETCH_HEAD` before another fetch replaces it, as described in [Reuse a sandbox for a follow-up](./reuse-a-sandbox-for-a-follow-up.md). If your current change does not depend on them, stay on your branch and resolve the differences when you merge.

## 4. On the host: fetch new commits

The `sandbox-<my-change>` remote is reachable again while the sandbox runs. Fetch new commits as described in [Fetch and review the result on the host](./change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host).

To stop the sandbox again while keeping the clone, run `sbx stop <my-change>` on the host. To remove the sandbox and its clone, follow [Clean up](./change-an-existing-repository.md#6-clean-up).
