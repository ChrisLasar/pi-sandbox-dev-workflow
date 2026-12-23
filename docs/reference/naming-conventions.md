---
title: Naming conventions
parent: Reference
nav_order: 4
---

# Naming conventions

The Git-based clone-mode workflow involves four names per change: the sandbox name, the `sbx` remote on the host, the branch inside the sandbox, and the local branch on the host. Tracking unrelated names across these four places adds mental load during fetch, update, review, and cleanup.

This page proposes a naming convention that derives all four names from a single slug, written as `<my-change>` in the guides. The convention is a suggestion, not a requirement; adapt it if your project or team follows different branch rules.

| Item | Suggested pattern | Example | Set by | Notes |
| --- | --- | --- | --- | --- |
| Sandbox name | `<my-change>` | `login-form` | You (`sbx env run --name`) | Lowercase ASCII kebab-case without `/`. |
| Sandbox remote on the host | `sandbox-<my-change>` | `sandbox-login-form` | `sbx` | Derived automatically from the sandbox name in clone mode and removed by `sbx env rm`. |
| Sandbox branch | `feat/<my-change>` | `feat/login-form` | You or Pi | Suggested default feature branch inside the sandbox clone. |
| Follow-up branch | `feat/<my-change>-follow-up` | `feat/login-form-follow-up` | You or Pi | Suggestion when reusing the sandbox for a follow-up from updated host `main`. |
| Local host branch | Same as sandbox branch | `feat/login-form` | You | Checked out with `--no-track` so a plain `git push` cannot target the sandbox remote. |
| Base branch | `main` (`origin/main`) | `main` (`origin/main`) | Your repository | Replace `main` and `origin/main` with your repository's default branch if different. |

## Sandbox name format

As a suggestion, choose `<my-change>` as lowercase ASCII letters, numbers, and hyphens without slashes, for example `login-form`. Docker Sandboxes accepts 2-63 ASCII letters, numbers, hyphens, or periods for `--name`; each dot-separated part starts and ends with a letter or number, periods are rejected with `--cloud`, and `default` (plus Windows device names such as `con`) are reserved. See the [Docker `sbx create` reference](https://docs.docker.com/reference/cli/sbx/create/) for the full CLI rules.

Because branch prefixes such as `feat/` contain `/`, putting the prefix only on the Git branch name keeps the sandbox name valid as a plain slug.

## Identical branch names and deviations

The convention suggests using the same branch name inside the sandbox and on the host. When both branches share one name, fetch, fast-forward update, comparison, and cleanup commands need no mental mapping between two branch names. If you choose different names on the sandbox and the host, track that mapping explicitly when fetching and updating.

For other branch prefixes such as `fix/<my-change>`, `docs/<my-change>`, or `chore/<my-change>`, you can keep the sandbox name as `<my-change>` and use the same full branch name on both sides.

When reusing a running sandbox, the suggested branch name depends on whether you are revising the same change or starting a follow-up:

- For a revision of the same change, continue on `feat/<my-change>` so review updates stay on one branch and fast-forward cleanly on the host; see [Revise the same branch](../how-tos/change-an-existing-repository.md#revise-the-same-branch).
- For a follow-up from updated host `main`, keep the sandbox name and `sandbox-<my-change>` remote unchanged and create a new matching branch such as `feat/<my-change>-follow-up` on both the sandbox and the host. Starting from the host's updated `main` keeps the earlier branch intact, avoids diverging from a `feat/<my-change>` branch that was already pushed or merged (including after a squash merge), and keeps the review diff scoped to the follow-up; see [Reuse a sandbox for a follow-up](../how-tos/reuse-a-sandbox-for-a-follow-up.md).
