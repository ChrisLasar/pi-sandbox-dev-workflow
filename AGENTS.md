# Project instructions for agents

## Purpose of this repository

This repository documents a personal workflow for agent-assisted development with Pi. The English how-tos in `docs/` cover individual tasks, including setting up a new machine and using the small scripts for recurring tasks. When changing a script, update its how-to as well.

Keep the setup simple. Prefer few prerequisites and short, easy-to-follow steps. Add tools, dependencies, configuration, or automation only when they meet a concrete need that the existing setup cannot reasonably handle.

## Workflow

1. The documented `sbx` workflow assumes the developer explicitly starts Pi in a sandbox and works interactively in the Pi shell. Use `--clone` for regular project work and direct mode only for short-lived projects or experiments. You may edit this repository in the existing working tree. Do not create a separate `sbx` sandbox unless the user asks for one.
2. Prepare changes so the user can review and validate them in VS Code. Report which checks ran and what remains unverified.
3. The user validates the results in VS Code and pushes them to GitHub. Agents do not push.

## Official online documentation for agents

Prefer direct Markdown links when looking up a topic so you do not have to navigate HTML pages.

- **`sbx` (Docker Sandboxes):** [Overview](https://docs.docker.com/ai/sandboxes.md), [CLI reference](https://docs.docker.com/reference/cli/sbx.md), and [`sbx create` with `--clone`](https://docs.docker.com/reference/cli/sbx/create.md). See the [Docker documentation index for LLMs](https://docs.docker.com/llms.txt) for more topics.
- **Pi:** [Coding agent README](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/README.md) for an overview and [settings](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/settings.md) for a direct Markdown reference.
