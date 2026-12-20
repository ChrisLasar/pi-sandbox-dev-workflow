---
title: Reuse a sandbox for a follow-up
parent: How-to guides
nav_order: 9
---

# Reuse a sandbox for a follow-up

Use this guide after merging a change into `main` if you want to start another branch in the same running clone-mode sandbox. Replace `<my-change>` with the existing sandbox name.

After a merge on the host, Pi is still on the old branch. Fetch the host's local `main` into the sandbox first. This works without pushing or accessing GitHub from inside the sandbox.

## 1. On the host: check the base branch

Use `git status` to confirm that `main` is checked out and the working tree is clean. Use `git log -1 --oneline` to verify that it contains the commit you expect. If the pull request was merged on GitHub, update your local `main` first.

## 2. In Pi: create a branch from the host's `main`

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

## 3. On the host: fetch and review the follow-up

Follow the [host review workflow](./change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host) with the new branch. The sandbox name stays the same. From a clean working tree, run:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change>-follow-up sandbox-<my-change>/feat/<my-change>-follow-up
```

Compare the follow-up with `main` in VS Code and test it. If everything looks good, use the process your project requires:

- **Pull request:** Follow the [push instructions](./change-an-existing-repository.md#push-the-feature-branch) with `feat/<my-change>-follow-up` and open a pull request. Use this option if direct pushes to `main` are blocked.
- **Merge directly into `main`:** Check that local `main` is up to date. Switch to it with `git switch main`, then run `git merge --ff-only feat/<my-change>-follow-up`. If the merge succeeds, test again and push it yourself with `git push origin main`.

## If `git merge --ff-only` fails

The target branch stays unchanged. Check whether new commits were made independently on the host, in the sandbox, or on GitHub. Decide how to integrate those changes before pushing.
