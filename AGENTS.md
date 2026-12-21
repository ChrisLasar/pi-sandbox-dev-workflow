# Project instructions for agents

## Purpose of this repository

This repository documents workflows that let developers run agentic development work on their own machines, with the agent isolated in a sandbox and the developer reviewing the result before publishing it. The motivation is to avoid dependence on a single provider: a hosted agent platform or a single model provider sets prices and limits for the whole workflow, and a price rise or tighter limits forces the developer to accept new conditions or rebuild the workflow. Keep the workflows flexible instead: describe each workflow in terms of an agent harness, an isolation mechanism, a model provider, and review, so individual tools can be replaced and the workflow can adapt to the project. Pi is the first agent harness and Docker Sandboxes (`sbx`) the first isolation mechanism. The only workflow documented so far is a simple Git-based one; temporary projects without Git and workflows with closer GitHub interaction are planned directions, so do not present them as documented until a page describes them. The [home page](./docs/index.md) covers the motivation, the starter-kit contents, and the abstract idea of adaptable workflows without naming a specific model provider or listing unbuilt workflows. Write documentation in English.

Keep the setup simple. Prefer few prerequisites and short, easy-to-follow steps. Add tools, dependencies, configuration, or automation only when they meet a concrete need that the existing setup cannot reasonably handle.

## Documentation

Load the `technical-writing` skill for technical prose.

Show how this starter kit uses `sbx` in practical workflows. Keep the commands and settings needed to follow each example, and link to the relevant Docker documentation for general installation, configuration, and CLI behavior.

Follow [Diátaxis](https://diataxis.fr/) for all documentation in `docs/`. Choose the page type by what the reader needs:

| Directory | Reader need | Page content |
| --- | --- | --- |
| `docs/tutorials/` | Learn by doing | A guided exercise with a defined outcome and checkpoints. |
| `docs/how-tos/` | Accomplish a task | Steps for a specific goal in the reader's own project or setup. |
| `docs/reference/` | Look up facts | Configuration keys, defaults, commands, and behavior. |
| `docs/explanation/` | Understand the workflow | Concepts, rationale, and trade-offs. |

Describe what a tool does, not what it leaves undone. Name the condition under which the reader gets a different result instead of stating the absent behavior.

Name the kit that provides a feature the text relies on, such as a prompt template or stored Pi sessions, at the place where the text uses it. Describe kits as adaptable configuration snippets, and state which configuration loads a kit when that matters. Do not divide kits into default and optional categories. Present the repository's environment files as examples that readers can use, adapt, or replace with their own configuration. Do not assume readers use `sbxenv.global.yaml`.

In the site navigation, keep guides for using or adapting the starter kit separate from guides for maintaining this repository or its site. Use `parent: Contributing and maintenance` for maintenance guides. For example, the [preview guide](./docs/how-tos/preview-documentation.md) appears in that section without moving out of `docs/how-tos/`.

Give each page one primary purpose. If a topic needs several types, split the content and link between them rather than duplicating it. When changing a script, kit, or configuration key, check the relevant how-to, reference, and `sbxenv` examples. Update any that no longer match.

Give new pages `title` and `nav_order` in their YAML front matter. For subpages, set `parent` to the section index title. Leave `parent` unset on top-level pages. Use relative links with the `.md` extension for other documentation pages.

When adding or moving pages or changing `docs/_config.yml`, verify the generated HTML from the [Jekyll preview](./docs/how-tos/preview-documentation.md) (for example `#site-nav` and the rendered page content) to confirm navigation order and output structure. For changes to custom styles or Mermaid diagrams, report that visual rendering remains to be checked in the host browser via the forwarded preview port.

Check internal links and anchors with `python3 scripts/check-doc-links.py` against the running Jekyll preview, or with `--page /<section>/<page>.html` for a single page. The script reports missing pages and anchors and exits nonzero when it finds one.

If the Jekyll kit is enabled, leave its preview server on sandbox port `4000` running. For a separate test server, use a free port other than `4000` and a temporary `--destination`. Stop only the process you started, not all Jekyll processes.

## Workflow

In the documented `sbx` workflow, the developer starts Pi and works interactively in the Pi shell. The workflow uses `--clone` for regular project work and direct mode only for short-lived projects or experiments.

When working on this repository:

- Use the existing working tree. Do not create a separate `sbx` sandbox unless the user asks for one.
- Prepare changes for the user to review in VS Code. Commit only when the user asks. Do not push to GitHub; the user reviews and pushes from the host.
- Report which checks ran and what remains unverified. In clone mode, distinguish uncommitted changes from commits the user can fetch. Include the actual sandbox name in any required host steps.

Use `.pi/settings.json` for Pi settings that apply only to this repository. Do not change global Pi settings or document repository-specific Pi settings as workflow defaults.

## Official online documentation for agents

Prefer direct Markdown links when looking up a topic so you do not have to navigate HTML pages.

- **`sbx` (Docker Sandboxes):** [Overview](https://docs.docker.com/sandboxes-cli.md), [CLI reference](https://docs.docker.com/reference/cli/sbx.md), and [`sbx create` with `--clone`](https://docs.docker.com/reference/cli/sbx/create.md). See the [Docker documentation index for LLMs](https://docs.docker.com/llms.txt) for more topics.
- **Pi:** [Coding agent README](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/README.md) for an overview and [settings](https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/settings.md) for a direct Markdown reference.
