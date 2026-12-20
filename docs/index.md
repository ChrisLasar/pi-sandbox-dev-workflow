---
title: Home
nav_order: 1
permalink: /
---

# Pi Sandbox Development Workflow

This project documents a personal workflow for using Pi in Docker Sandboxes (`sbx`). The goal is to make a new machine easy to set up and keep day-to-day project work separate from the host checkout, with as few tools and settings as possible.

For regular project work, run Pi interactively in a sandbox in clone mode. Fetch the agent's commits back to the host, review and test them in VS Code, and push to GitHub yourself. Use direct mode only for short-lived projects or experiments.

## Find the right guide

| If you want to… | Go to… |
| --- | --- |
| Prepare your machine for Pi and Docker Sandboxes | [Set up a machine](./how-tos/set-up-a-machine.md) |
| Learn by making and fetching a small change in a practice repository | [Make your first change with Pi](./tutorials/first-sandbox-change.md) |
| Make and review a change in your own project | [Change an existing repository](./how-tos/change-an-existing-repository.md) |
| Validate a sandbox configuration before installing it | [Test sandbox changes](./how-tos/test-sandbox.md) |
| Look up configuration, kits, or script behavior | [Reference](./reference/index.md) |
| Understand why the workflow uses clone mode and how the Git repositories fit together | [Explanation](./explanation/index.md) |
