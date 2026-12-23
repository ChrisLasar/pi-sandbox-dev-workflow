# pi-sandbox-dev-workflow

Workflows for developers who run agentic development work on their own machines without depending on a single hosted agent platform or model provider: the agent works isolated in a Docker Sandbox (`sbx`), and the developer reviews the result before publishing it. Use the Git-based review workflow with Pi, example configuration, sandbox kits, and smoke-test script as starting points for building your own workflow.

Start with the [documentation](./docs/index.md) or browse the [published site](https://chrislasar.github.io/pi-sandbox-dev-workflow/). The [agent instructions](./AGENTS.md) describe how Pi and GitHub Copilot should work in this repository.

The documentation follows [Diátaxis](https://diataxis.fr/), with separate tutorials, how-to guides, reference, and explanation. To preview this site, see [Contributing and maintenance](./docs/contributing/index.md).

## Install the documentation skills

If you plan to contribute to this repository's documentation, install both skills before you start. You can use the starter kit without them. Run these commands on the host to add the skills to the [shared `sbx` skill store](https://docs.docker.com/sandboxes-cli/workflows/agent-skills/):

```bash
sbx skills add github/awesome-copilot --skill documentation-writer
sbx skills add riekelt/technical-writer --skill technical-writing
```

Start a new Pi session in a local sandbox with the shared store mounted. To explicitly request a read-only mount when creating a sandbox, set `sandboxOptions.skills: readonly` in `sbxenv.yaml`.
