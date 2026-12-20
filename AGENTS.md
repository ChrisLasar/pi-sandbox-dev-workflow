# Project instructions for agents

## Purpose of this repository

This repository documents a personal workflow for agent-assisted development with Pi. Write documentation in English.

Keep the setup simple. Prefer few prerequisites and short, easy-to-follow steps. Add tools, dependencies, configuration, or automation only when they meet a concrete need that the existing setup cannot reasonably handle.

## Documentation

Load the `technical-writing` skill for technical prose.

Follow [Diátaxis](https://diataxis.fr/) for all documentation in `docs/`. Choose the page type by what the reader needs:

| Directory | Reader need | Page content |
| --- | --- | --- |
| `docs/tutorials/` | Learn by doing | A guided exercise with a defined outcome and checkpoints. |
| `docs/how-tos/` | Accomplish a task | Steps for a specific goal in the reader's own project or setup. |
| `docs/reference/` | Look up facts | Configuration keys, defaults, commands, and behavior. |
| `docs/explanation/` | Understand the workflow | Concepts, rationale, and trade-offs. |

Give each page one primary purpose. If a topic needs several types, split the content and link between them rather than duplicating it. When changing a script, update its how-to and any affected reference.

Give new content pages `title`, `parent` (the section index title), and `nav_order` in their YAML front matter. Use relative links with the `.md` extension for other documentation pages. When adding or moving pages, check navigation and links in the [Jekyll preview](./docs/how-tos/preview-documentation.md).

## Workflow

1. The documented `sbx` workflow assumes the developer explicitly starts Pi in a sandbox and works interactively in the Pi shell. Use `--clone` for regular project work and direct mode only for short-lived projects or experiments. You may edit this repository in the existing working tree. Do not create a separate `sbx` sandbox unless the user asks for one.
2. Prepare changes so the user can review and validate them in VS Code. Report which checks ran and what remains unverified.
3. The user validates the results in VS Code and pushes them to GitHub. Agents do not push.

## Official online documentation for agents

Prefer direct Markdown links when looking up a topic so you do not have to navigate HTML pages.

- **`sbx` (Docker Sandboxes):** [Overview](https://docs.docker.com/ai/sandboxes.md), [CLI reference](https://docs.docker.com/reference/cli/sbx.md), and [`sbx create` with `--clone`](https://docs.docker.com/reference/cli/sbx/create.md). See the [Docker documentation index for LLMs](https://docs.docker.com/llms.txt) for more topics.
- **Pi:** [Coding agent README](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/README.md) for an overview and [settings](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/settings.md) for a direct Markdown reference.
