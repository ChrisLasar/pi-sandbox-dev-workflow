---
title: Git-based review workflow
parent: How-to guides
nav_order: 3
has_toc: false
---

# Git-based review workflow

Fetch Pi's commits from a sandbox clone and review them on the host before pushing. Before you start, [set up your machine](./set-up-a-machine.md) and [connect a model provider](./connect-a-model-provider.md).

- [Make your first change with Pi](../tutorials/first-sandbox-change.md): practice fetching a sandbox commit into a disposable repository.
- [Change an existing repository](./change-an-existing-repository.md): review Pi's change in your own project before pushing it from the host.
- [Reuse a sandbox for a follow-up](./reuse-a-sandbox-for-a-follow-up.md): start another change from the host's updated `main`.
- [Restart a sandbox and resume work](./restart-a-sandbox.md): continue in a sandbox you stopped or left earlier.
- [Review sandbox changes in VS Code](./review-sandbox-changes-in-vs-code.md): compare a fetched feature branch with its base in the Source Control Graph or run review tasks.
- [Set up VS Code for sandbox review](./set-up-vs-code-for-sandbox-review.md): copy and adapt the example `.vscode/tasks.json` and `.vscode/settings.json` files.

See [why the workflow uses clone mode](../explanation/clone-mode.md) to understand how the sandbox and host repositories fit together.
