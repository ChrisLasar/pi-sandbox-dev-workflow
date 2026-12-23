---
title: Kits
parent: Reference
nav_order: 2
render_with_liquid: false
---

# Kits

Kits are reusable configuration snippets for adding tools and capabilities to a sandbox. They help you get started quickly. Review each kit and adapt it where your project needs different packages, versions, permissions, or settings.

Add a kit to the `kits` list in the [sandbox configuration](./sandbox-configuration.md#configuration-files). To change a local kit, copy its directory into your project, adapt the copy, and reference that directory in `kits`.

| Kit | What it provides |
| --- | --- |
| `docker.io/sbx/pi` | Pi, pinned by digest in `sbxenv.global.yaml`. |
| `sbx/pi-sessions:latest` | Pi sessions and personal settings that stay on the host when the sandbox is removed. |
| [`pi-packages`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-packages/pi-packages.yaml) | Global Pi packages from npm. See [Pi package list](#pi-package-list). |
| [`pi-prompts`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) | The `/commit` prompt template. |
| [`python`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/python/python.yaml) | Python 3 and support for virtual environments. |
| [`openrouter`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/openrouter/openrouter.yaml) | Runtime access to `openrouter.ai:443`. The API key is configured separately when you [connect a model provider](../how-tos/connect-a-model-provider.md). |
| [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) | The Pi extension and network destinations used to [enable web search and video analysis](../how-tos/enable-web-search.md). |
| [`pi-skills`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-skills/pi-skills.yaml) | GitHub skills installed with the skills.sh CLI in `~/.local/share/pi-skills/` and registered in Pi's user settings inside the sandbox. Accepts the `skills` kit argument (`owner/repo:skill` entries, separated by spaces, commas, or newlines), which defaults to `github/awesome-copilot:documentation-writer riekelt/technical-writer:technical-writing`. See [Install skills in Pi](../how-tos/install-skills.md). |
| [`jekyll`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/jekyll/jekyll.yaml) | Ruby, Bundler, and a server listening on sandbox port 4000 to [preview the documentation](../how-tos/preview-documentation.md). Requires `sbx` v0.47.0 or later. |
| [`headless-browser`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/headless-browser/headless-browser.yaml) | The `chromium-headless-shell` browser for automated or screenshot checks of rendered pages without a browser window. |

## Pi package list

The `pi-packages` kit accepts `args.packages` as a string of one or more `npm:` package sources separated by spaces, commas, or newlines. Sources can include a version or tag, for example `npm:@example/pi-tools@1.0.0`. The supplied list replaces the kit default, `npm:@juicesharp/rpiv-ask-user-question`.

The global configuration example, `sbxenv.global.yaml`, supplies the list explicitly. To use your own list, edit the entry that loads the kit:

```yaml
kits:
  - source: ${{ env.fileDir }}/.sbx-kits/pi-packages
    args:
      packages: |
        npm:@juicesharp/rpiv-ask-user-question
```
