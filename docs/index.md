---
title: Home
nav_order: 1
permalink: /
---

# Agentic development workflows on your own machine

This project is a starter kit for running agentic development work on your own machine. It combines a documented workflow, reusable sandbox configuration, modular kits, and a smoke-test script so you can start with a working setup and adapt it to your own projects. The agent runs in a local sandbox, and you review the result on the host before publishing it.

## Provider dependence

A hosted agent platform bundles the execution environment, the agent software, and model access into one provider's service. The provider sets the prices and limits for that bundle. If the provider raises prices, tightens limits, or changes the service, the developer has to adapt an established workflow to new conditions or rebuild it elsewhere.

This dependence also narrows the workflow itself. The platform decides where the agent runs, which tools it can use, and how its steps fit together. A workflow shaped around those decisions is hard to move and hard to adapt to a project that needs a different shape.

## Local workflows with replaceable parts

The workflows in this project run on a platform the developer controls, such as their own computer. The agent runs commands in a local sandbox, while requests to a remote model provider still leave the machine.

To keep individual tools replaceable, each workflow separates four roles: an agent harness, an isolation mechanism, a model provider, and a review step on the host. Different projects can combine these roles into different workflow shapes. This starter kit starts with Pi as the agent harness, Docker Sandboxes (`sbx`) as the isolation mechanism, and a Git-based workflow.

## Starter kit contents

The documentation covers a Git-based workflow in clone mode. You start Pi in an isolated sandbox, fetch the resulting commits back to your host repository, review them locally, and push from the host. The guides also show how to [reuse a sandbox for a follow-up](./how-tos/reuse-a-sandbox-for-a-follow-up.md) and [open a web preview](./how-tos/open-a-web-preview.md) of a sandboxed development server in your host browser.

Alongside the guides, the repository provides global and project-level sandbox environment files and modular kits that you can extend for your own repositories. The default setup includes persistent Pi sessions on the host, Python 3, and a `/commit` prompt template. Optional kits add capabilities per project, such as [web search in Pi](./how-tos/enable-web-search.md) and [writing skills](./how-tos/install-writing-skills.md).

Before installing changes to your global configuration or custom kits, you can validate them with the included smoke-test script. It tests your candidate files in a temporary Git repository and leaves your installed host configuration unchanged.

## Choose a starting point

| Goal | Page |
| --- | --- |
| Prepare your machine for Pi and Docker Sandboxes | [Set up a machine](./how-tos/set-up-a-machine.md) |
| Learn by making and fetching a small change in a practice repository | [Make your first change with Pi](./tutorials/first-sandbox-change.md) |
| Make and review a change in your own project | [Change an existing repository](./how-tos/change-an-existing-repository.md) |
| Add optional capabilities such as web search or a host web preview | [How-to guides](./how-tos/index.md) |
| Validate custom sandbox configuration or kits before installing them | [Test sandbox changes](./how-tos/test-sandbox.md) |
| Look up configuration, kits, or script behavior | [Reference](./reference/index.md) |
| Understand why the workflow uses clone mode and how the Git repositories fit together | [Why the workflow uses clone mode](./explanation/clone-mode.md) |
