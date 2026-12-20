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
| Learn by making and fetching a small change in a practice repository | [Tutorials](./tutorials/index.md) |
| Set up your machine, change a real project, or test a configuration | [How-to guides](./how-tos/index.md) |
| Look up configuration, kits, or script behavior | [Reference](./reference/index.md) |
| Understand why the workflow uses clone mode and how the Git repositories fit together | [Explanation](./explanation/index.md) |
