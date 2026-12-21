---
title: Reuse a sandbox for a follow-up
parent: Git-based review workflow
grand_parent: How-to guides
nav_order: 2
---

# Reuse a sandbox for a follow-up

Start a follow-up branch from the host's updated `main` without recreating your running clone-mode sandbox. Fetch `main` from the read-only host mount, so Pi needs no GitHub access for this step. Replace `<my-change>`, including the angle brackets, with the existing sandbox name.

## 1. On the host: check the base branch

Use `git status` to confirm that `main` is checked out and the working tree is clean. Use `git log -1 --oneline` to verify that it contains the commit you expect. If the pull request was merged on GitHub, update your local `main` first.

## 2. In Pi: create a branch from the host's `main`

Enter the commands one at a time in Pi. Use `!git status` to check that you are still on the previous feature branch. Save any uncommitted changes before continuing.

```text
!git fetch /run/sandbox/source main
```

After a successful fetch, compare the fetched host branch with the current sandbox branch:

```text
!git diff FETCH_HEAD HEAD
```

Resolve any unexpected differences before continuing. Create the branch before another fetch can replace `FETCH_HEAD`:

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

[Compare the checked-out follow-up with `main`](./change-an-existing-repository.md#compare-the-branch-with-main) and test it. If everything looks good, use the process your project requires:

For a pull request, [push the feature branch](./change-an-existing-repository.md#push-the-feature-branch) using `feat/<my-change>-follow-up`.

If the project allows direct pushes to `main`, check that local `main` is current. Switch to it with `git switch main` and run `git merge --ff-only feat/<my-change>-follow-up`. After a successful merge, test again before running `git push origin main`. If the [fast-forward merge fails](./change-an-existing-repository.md#git-merge---ff-only-fails), resolve the divergence before pushing.
