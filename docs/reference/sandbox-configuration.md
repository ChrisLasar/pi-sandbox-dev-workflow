---
title: Sandbox configuration and kits
parent: Reference
nav_order: 1
render_with_liquid: false
---

# Sandbox configuration and kits

The installed global file selects Pi and clone mode. The project file is optional and adds settings for one repository.

## Configuration files

| Source in this repository | Where `sbx` reads it | Purpose |
| --- | --- | --- |
| [`sbxenv.global.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) | `~/.sbxenv.yaml` via a symlink | Selects the Pi agent, enables clone mode, and loads the default kits. |
| [`sbxenv.project.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) | Optional `sbxenv.yaml` in the project root | Provides examples for project-specific overrides. |

Without path arguments, `sbx env` combines the installed global settings with project settings. Project settings override individual values and extend lists such as `kits`. When you pass paths explicitly, `sbx env` skips `~/.sbxenv.yaml` unless you include it. See the [Docker environment file reference](https://docs.docker.com/ai/sandboxes/configuration/environment-files/).

| Global key | Value | Usage |
| --- | --- | --- |
| `schemaVersion` | `"1"` | Selects the environment file schema. |
| `agent` | `pi` | Selects Pi for the interactive session. |
| `workspace.path` | `${{ env.projectDir }}` | Uses the repository directory as the workspace. |
| `workspace.clone` | `true` | Gives the sandbox a separate clone. |
| `kits` | [Default kits](#default-kits) | Loads the base Pi kit and the listed add-ons. |

`${{ env.fileDir }}` resolves relative to each configuration file. For `~/.sbxenv.yaml` it resolves to the home directory, where `~/.sbx-kits` links to `sandbox/` in this repository. For a project-root `sbxenv.yaml`, it resolves to the project directory.

`sbx` applies kit configuration and secrets when it creates a sandbox. Recreate the sandbox to pick up changes to those settings.

## Default kits

| Kit | What it provides |
| --- | --- |
| `docker.io/sbx/pi` | Pi, pinned by digest in the global configuration. |
| `sbx/pi-sessions:latest` | Pi sessions and personal settings that stay on the host when the sandbox is removed. |
| [`pi-packages`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-packages/pi-packages.yaml) | The global Pi package `npm:@juicesharp/rpiv-ask-user-question`. |
| [`pi-prompts`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) | The `/commit` prompt template. |
| [`python`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/python/python.yaml) | Python 3 and support for virtual environments. |
| [`openrouter`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/openrouter/openrouter.yaml) | Runtime access to `openrouter.ai:443`. The API key is configured separately when you [connect a model provider](../how-tos/connect-a-model-provider.md). |

## Optional kits

| Kit | What it provides |
| --- | --- |
| [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) | The Pi extension and network destinations used to [enable web search and video analysis](../how-tos/enable-web-search.md). |
| [`pi-skills`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-skills/pi-skills.yaml) | The `documentation-writer` and `technical-writing` skills, installed with the skills.sh CLI in `~/.local/share/pi-skills/` and registered in Pi's user settings inside the sandbox. See [Install writing skills](../how-tos/install-writing-skills.md). |
| [`jekyll`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/jekyll/jekyll.yaml) | Ruby, Bundler, a server listening on sandbox port 4000 to [preview the documentation](../how-tos/preview-documentation.md), and the `chromium-headless-shell` browser to [check a rendered page](../how-tos/preview-documentation.md#check-a-rendered-page). Requires `sbx` v0.47.0 or later. |

## Project overrides

The project template enables only `schemaVersion: "1"`. Its other entries are commented-out examples.

| Key | Template example | Usage |
| --- | --- | --- |
| `env` | `NODE_ENV: development` | Set environment variables for the project. |
| `ports` | `sandbox: 5173`, `host: 5173` | Map a sandbox port to a host port. |
| `kits` | `pi-web-access`, `pi-skills`, a project-specific kit | Load additional kits for the project. |
| `sandboxOptions` | `memory: 4g`, `cpus: 4` | Set sandbox resources. See [personal settings](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings) for a local override file. |

## macOS requirements

On macOS, [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) requires Apple Silicon and macOS 14 or later, but not Docker Desktop. Native dependencies in the sandbox target `linux/arm64`; host-built `node_modules` and Python virtual environments are not portable to that environment.

## Host clipboard access

The `clipboard.textCopy` key is a host `sbx` setting, not part of the environment files above. Set it to let sandbox processes write text to the host clipboard, which enables Pi's `/copy` command and mouse selection:

```bash
sbx settings set clipboard.textCopy true
```

The setting applies to all local sandboxes, including those already running. Sandbox processes can then replace text on the host clipboard. When running untrusted code, check clipboard contents before pasting. In Ghostty, hold `Shift` while selecting text to use the terminal's native selection.
