---
title: Sandbox lifecycle
parent: Explanation
nav_order: 3
---

# Sandbox lifecycle

A sandbox is running, stopped, or removed. Stopping a sandbox keeps its clone, the commits, and any uncommitted edits, so a restart continues on the same branch. Removing a sandbox deletes the clone, and commits that exist only there are lost with it. Whether you restart the existing sandbox or create a new one depends on the task and on whether the sandbox configuration changed since creation.

## Sandbox states

| Action | Sandbox | Clone, commits, and uncommitted edits | `sandbox-<my-change>` remote on the host |
| --- | --- | --- | --- |
| Leave Pi | Keeps running | Stay | Available |
| `sbx stop` | Stops | Stay | Unavailable until the sandbox restarts |
| `sbx env rm` | Removes the sandbox and the clone | Deleted | Removed |

With the [`sbx/pi-sessions` kit](../reference/sandbox-configuration.md#default-kits), Pi sessions are stored on the host and stay available when the sandbox stops or is removed.

The host reaches the clone only while the sandbox runs, so [fetch commits to the host](../how-tos/change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host) before you stop it. For what removal deletes, see [Sandbox removal](./clone-mode.md#sandbox-removal).

## Restarting a sandbox

Run `sbx env run --name <my-change>` again from the project root on the host. If the sandbox already exists, `sbx` starts it and attaches to it without provisioning it again. The sandbox reuses the clone with its branch, commits, and uncommitted edits.

`sbx` provisions kits, secrets, and other [configuration](../reference/sandbox-configuration.md#configuration-files) when it creates a sandbox. To use changed settings, create a new sandbox.

The clone keeps the state of the host repository from its creation. To use a host branch that gained commits since then as the base for further work, fetch it from the read-only host mount as described in [Reuse a sandbox for a follow-up](../how-tos/reuse-a-sandbox-for-a-follow-up.md).

The steps for restarting, reopening the previous Pi session, and comparing with the host's `main` are in [Restart a sandbox and resume work](../how-tos/restart-a-sandbox.md).

## Reuse or create a new sandbox

Reuse the existing sandbox when the work belongs to the change already in its clone. Create a new sandbox when the work needs a clean clone or a configuration that differs from the one the sandbox was created with.

| Situation | Sandbox and branch | Guide |
| --- | --- | --- |
| Revise the change after a test or review | Same sandbox, same feature branch | [Revise the same branch](../how-tos/change-an-existing-repository.md#revise-the-same-branch) |
| Build on a change that is already in the host's `main` | Same sandbox, new branch fetched from the read-only host mount | [Reuse a sandbox for a follow-up](../how-tos/reuse-a-sandbox-for-a-follow-up.md) |
| Continue work after leaving Pi or stopping the sandbox | Same sandbox, previous Pi session | [Restart a sandbox and resume work](../how-tos/restart-a-sandbox.md) |
| Start an unrelated change | New sandbox with its own name, cloned from the current base branch | [Change an existing repository](../how-tos/change-an-existing-repository.md) |
| Use changed kits, secrets, or configuration | New sandbox. To keep the name, fetch all needed commits, remove the old sandbox, then create it again | [Fetch and review the result on the host](../how-tos/change-an-existing-repository.md#4-fetch-and-review-the-result-on-the-host), [Clean up](../how-tos/change-an-existing-repository.md#6-clean-up) |
| Discard the clone and its uncommitted edits | Fetch the commits you want to keep, then remove the sandbox and create a new one | [Clean up](../how-tos/change-an-existing-repository.md#6-clean-up) |

A new sandbox name keeps the old sandbox available while the new one runs. A running sandbox uses host memory and CPU up to its [assigned resources](../reference/sandbox-configuration.md#project-overrides), so remove sandboxes you no longer need.
