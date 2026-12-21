---
title: Review sandbox changes in VS Code
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 4
---

# Review sandbox changes in VS Code

Use the Source Control Graph to review the files changed on a sandbox feature branch. First, [fetch and check out the feature branch on the host](./change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host).

1. Open the host repository in VS Code and select **Source Control**.
2. In the **Source Control Graph**, right-click the tip commit of the feature branch.
3. Choose **Compare with...** and select `main`, or select `origin/main` to use the remote-tracking branch. To refresh `origin/main` before comparing, run `git fetch origin` in the host terminal.
4. Open the changed files in the comparison to inspect their diffs. The comparison shows changes from the common ancestor to the feature branch tip and leaves the working files unchanged.

Choose the base explicitly with **Compare with...**. **Compare with Merge Base** infers the base from the branch's source, which may select a ref from the sandbox remote.

Run your project's checks on the checked-out branch, then [decide what to do after review](./change-an-existing-repository.md#5-decide-what-to-do-after-review).
