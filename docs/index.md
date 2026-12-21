---
title: Home
nav_order: 1
permalink: /
---

# Agentic development workflows on your own machine

Let the agent do the work in a local sandbox while you stay in control of what you accept and publish. The agent works in a separate Git clone, leaving your working tree untouched. You bring its commits back for review, then decide what to integrate into your project or push to a remote.

This starter kit combines a documented workflow, reusable sandbox configuration, modular kits, and a smoke-test script so you can start with a working setup and adapt it to your own projects.

## Adaptable local workflows

A hosted agent platform bundles execution, the agent, and model access under one provider's prices and limits. Running the workflow on your own machine avoids that single-provider lock-in.

To keep tools replaceable and workflows adaptable across projects, this approach separates four roles: an agent harness, an isolation mechanism, a model provider, and review. This starter kit uses Pi as the agent harness and Docker Sandboxes (`sbx`) as the isolation mechanism. See [Why keep the workflow adaptable](./explanation/adaptable-workflows.md) for the full rationale, role breakdown, and trade-offs.

The examples show how to use `sbx` as one part of a development workflow you can adapt to your own projects. For how to use and configure `sbx` itself, see Docker’s [Sandboxes CLI documentation](https://docs.docker.com/sandboxes-cli/).

## Starter kit contents

The [Git-based review workflow](./how-tos/git-based-review-workflow.md) uses a sandbox in clone mode. You start Pi in an isolated sandbox, fetch the resulting commits back to your host repository, review them locally, and push from the host. The guides also show how to [reuse a sandbox for a follow-up](./how-tos/reuse-a-sandbox-for-a-follow-up.md) and [open a web preview](./how-tos/open-a-web-preview.md) of a sandboxed development server in your host browser.

Alongside the guides, the repository provides example environment files and modular [kits](./reference/kits.md). Each kit is a reusable configuration snippet that gives you a quick starting point. Use the examples as they are, adapt them to your project, or build an entirely different configuration. The kit examples cover persistent Pi sessions on the host, Python 3, a `/commit` prompt template, [web search in Pi](./how-tos/enable-web-search.md), and [writing skills](./how-tos/install-writing-skills.md).

Before installing changes to your global configuration or custom kits, you can validate them with the included smoke-test script. It tests your candidate files in a temporary Git repository and leaves your installed host configuration unchanged.

## Choose a starting point

| Goal | Page |
| --- | --- |
| Understand why the workflow separates four roles and avoids provider lock-in | [Why keep the workflow adaptable](./explanation/adaptable-workflows.md) |
| Prepare your machine for Pi and Docker Sandboxes | [Set up a machine](./how-tos/set-up-a-machine.md) |
| Learn by making and fetching a small change in a practice repository | [Make your first change with Pi](./tutorials/first-sandbox-change.md) |
| Make and review a change in your own project | [Change an existing repository](./how-tos/change-an-existing-repository.md) |
| Add capabilities such as web search or a host web preview | [Sandbox tasks](./how-tos/index.md#sandbox-tasks) |
| Validate custom sandbox configuration or kits before installing them | [Test sandbox changes](./how-tos/test-sandbox.md) |
| Look up configuration, kits, or script behavior | [Reference](./reference/index.md) |
| Understand why the workflow uses clone mode and how the Git repositories fit together | [Why the workflow uses clone mode](./explanation/clone-mode.md) |
| Know what survives stopping a sandbox and when to restart or replace it | [Sandbox lifecycle](./explanation/sandbox-lifecycle.md) |
