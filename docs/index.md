---
title: Home
nav_order: 1
permalink: /
---

# Agentic development workflows on your own machine

This project helps developers run agentic development work without building their workflow around a hosted agent platform. The agent runs in a sandbox on the developer's own machine, and the developer reviews the result before publishing it.

## Provider dependence

A hosted agent platform bundles the execution environment, the agent software, and model access into one provider's service. The provider sets the prices and limits for that bundle. If the provider raises prices, tightens limits, or changes the service, the developer has to adapt an established workflow to new conditions or rebuild it elsewhere.

This dependence also narrows the workflow itself. The platform decides where the agent runs, which tools it can use, and how its steps fit together. A workflow shaped around those decisions is hard to move and hard to adapt to a project that needs a different shape.

## Local workflows with replaceable parts

The workflows in this project run on a platform the developer controls, such as their own computer. The agent runs commands in a local sandbox, but requests to a remote model provider still leave the machine.

To keep individual tools replaceable, each workflow is described through separate roles: an agent harness, an isolation mechanism, a model provider, and a review step on the host. Pi is the first agent harness and Docker Sandboxes (`sbx`) the first isolation mechanism. The aim is to make it easier to replace individual tools and adapt the workflow to the project.

## Current and planned workflows

The documentation covers one simple Git-based workflow: [Make your first change with Pi](./tutorials/first-sandbox-change.md) in a practice repository, or [Change an existing repository](./how-tos/change-an-existing-repository.md) in your own project.

Workflows for temporary projects without Git and workflows with closer GitHub integration are planned.

## Choose a starting point

| Goal | Page |
| --- | --- |
| Prepare your machine for Pi and Docker Sandboxes | [Set up a machine](./how-tos/set-up-a-machine.md) |
| Learn by making and fetching a small change in a practice repository | [Make your first change with Pi](./tutorials/first-sandbox-change.md) |
| Make and review a change in your own project | [Change an existing repository](./how-tos/change-an-existing-repository.md) |
| Validate a sandbox configuration before installing it | [Test sandbox changes](./how-tos/test-sandbox.md) |
| Look up configuration, kits, or script behavior | [Reference](./reference/index.md) |
| Understand why the workflow uses clone mode and how the Git repositories fit together | [Why the workflow uses clone mode](./explanation/clone-mode.md) |
