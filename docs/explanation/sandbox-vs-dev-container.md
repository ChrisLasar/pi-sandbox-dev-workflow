---
title: Why a sandbox instead of a dev container
parent: Explanation
nav_order: 4
---

# Why a sandbox instead of a dev container

Docker Sandboxes (`sbx`) and dev containers both build on Docker, but they answer different questions. A dev container gives you a reproducible toolchain to work in yourself. A sandbox gives an agent an isolated environment while you stay on the host and review the result. This difference in who works inside the container shapes every other property of the setup.

## Different primary users

In a dev container setup, your IDE attaches to the container and you edit, run, and debug inside it. The container reproduces the project toolchain so every team member works in the same environment.

In the sandbox workflow, the agent runs inside the sandbox and executes commands there. You interact with the agent and review its output on the host. Here the container confines what the agent can touch: your files, your credentials, and your network.

## How the environments differ

| Aspect | Dev container | `sbx` sandbox |
| --- | --- | --- |
| Who works inside | You, through an attached IDE or terminal | The agent, driven through Pi |
| Working tree | The host directory mounts into the container, so edits appear on the host immediately | [Clone mode](./clone-mode.md) keeps a separate clone for review before anything reaches the host; direct mode mounts the host tree |
| Network access | Docker's default networking with unrestricted outbound access | A proxy enforces a network policy with allow and deny rules per host |
| Credentials | Whatever you mount or forward, such as SSH agent, keys, or the Docker socket | The proxy injects Git credentials on requests; the sandbox holds no real tokens |
| Ports | The IDE forwards ports automatically | Publish ports explicitly with `sbx port publish`, see [Open a web preview](../how-tos/open-a-web-preview.md) |
| Configuration | `devcontainer.json` in the repository, shared with the team and usable in Codespaces | `sbxenv` files and kits on your machine, see [Sandbox configuration](../reference/sandbox-configuration.md) |

## Trade-offs for agentic work

A sandbox adds a security boundary that a dev container does not set up for you. The network policy controls which hosts the agent can reach, and the proxy keeps real credentials out of the container. Clone mode adds a review buffer on top: the agent's commits stay in the sandbox clone until you fetch and review them on the host, so your working tree stays free for your own parallel work. The isolation also keeps the four [workflow roles](./adaptable-workflows.md#four-workflow-roles) replaceable, because no IDE or platform defines how the pieces connect.

This boundary costs extra steps. Port publishing, network approvals, and fetching commits from the clone are manual, and removing a sandbox discards commits that exist only in its clone (see [Sandbox lifecycle](./sandbox-lifecycle.md)). When you run an agent inside a dev container instead, the agent gets Docker's default unrestricted network access and any credentials the container mounts, and its edits land in your host working tree immediately unless you configure the setup differently.

## Where each approach fits

Use a sandbox when an agent does the work and you review the result before it reaches your repository or the network. Use a dev container when you do the work yourself and want a reproducible, team-shared toolchain with IDE integration. A plain Docker container gives you full control over both setups, but you build credential handling, network policy, and Git synchronization yourself, which is what `sbx` already provides for the agent case.
