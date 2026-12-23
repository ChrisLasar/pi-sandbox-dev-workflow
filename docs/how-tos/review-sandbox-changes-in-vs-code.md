---
title: Review sandbox changes in VS Code
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 4
---

# Review sandbox changes in VS Code

Compare a fetched sandbox feature branch with its base in the Source Control Graph, and optionally use the starter kit's VS Code tasks to fetch, update, inspect, and check the branch on the host. The workflow uses the [suggested naming conventions](../reference/naming-conventions.md).

## Compare changed files in the Source Control Graph

First, [fetch and check out the feature branch on the host](./change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host) from a terminal or with the review tasks below.

1. Open the host repository in VS Code and select **Source Control**.
2. In the **Source Control Graph**, right-click the tip commit of the feature branch.
3. Choose **Compare with...** and select `main`, or select `origin/main` to use the remote-tracking branch. The review tasks refresh `origin/main` when they fetch; otherwise run `git fetch origin` in the host terminal first.
4. Open the changed files in the comparison to inspect their diffs. The comparison shows changes from the common ancestor to the feature branch tip and leaves the working files unchanged.

Choose the base explicitly with **Compare with...**. **Compare with Merge Base** infers the base from the branch's source, which may select a ref from the sandbox remote.

## Run review tasks during the workflow

To run fetch, update, summary, and cleanup checks from VS Code, first [set up VS Code for sandbox review](./set-up-vs-code-for-sandbox-review.md). Keep the sandbox running while a task fetches from `sandbox-<my-change>`, and run tasks from **Terminal > Run Task...** or **Tasks: Run Task** in the Command Palette. `Sandbox review: Fetch and check out` is the default build task, so **Terminal > Run Build Task...** starts it directly.

1. For the first review, run `Sandbox review: Fetch and check out`. It checks that the host working tree is clean, fetches `origin` and `sandbox-<my-change>`, and creates the local branch with `--no-track`. It fails if the local branch already exists.
2. For a revision round after Pi commits updates on the same branch, run `Sandbox review: Update branch (ff-only)`. It checks that the host working tree is clean, refreshes both remotes, switches to the branch, and fast-forwards it. If the fast-forward merge fails, the local branch stays unchanged; see [`git merge --ff-only` fails](./change-an-existing-repository.md#git-merge---ff-only-fails).
3. To check the scope and run tests, run `Sandbox review: Diff summary against base` to list commits in `<baseRef>..HEAD` and changed files in `<baseRef>...HEAD`. Then run your `Sandbox review: Run project checks` task on the checked-out branch.
4. Before stopping or removing the sandbox, run `Sandbox review: Check for unfetched sandbox commits`. It fetches `sandbox-<my-change>` and fails if any sandbox commits are missing from the local host branch. Uncommitted edits inside the sandbox are outside this check, and `sbx env rm` still deletes them.

After reviewing and running your project checks, [decide what to do after review](./change-an-existing-repository.md#5-decide-what-to-do-after-review).
