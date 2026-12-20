---
title: Home
nav_order: 1
permalink: /
---

# Pi Sandbox Development Workflow

This project documents a personal workflow for using Pi in Docker Sandboxes (`sbx`). The goal is to make a new machine easy to set up and keep day-to-day project work separate from the host checkout, with as few tools and settings as possible.

For regular project work, run Pi interactively in a sandbox in clone mode. Fetch the agent's commits back to the host, review and test them in VS Code, and push to GitHub yourself. Use direct mode only for short-lived projects or experiments.

## How-tos

- [Set up a machine](./how-tos/set-up-a-machine.md) — install Docker Sandboxes and configure OpenRouter and the shared sandbox defaults.
- [Change an existing repository](./how-tos/change-an-existing-repository.md) — run Pi in a sandbox, then bring the changes back to the host for review.
- [Test sandbox changes](./how-tos/test-sandbox.md) — smoke-test a candidate configuration without replacing the installed version.
- [Preview the documentation](./how-tos/preview-documentation.md) — build this Jekyll site in a sandbox and open it in your browser.
