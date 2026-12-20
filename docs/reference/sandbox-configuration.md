---
title: Sandbox configuration and kits
parent: Reference
nav_order: 1
render_with_liquid: false
---

# Sandbox configuration and kits

## Configuration files

| Source in this repository | Where `sbx` reads it | Purpose |
| --- | --- | --- |
| [`sbxenv.global.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) | `~/.sbxenv.yaml` via a symlink | Selects the Pi agent, enables clone mode, and loads the default kits. |
| [`sbxenv.project.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) | Optional `sbxenv.yaml` in the project root | Provides examples for project-specific overrides. |

Without explicit file paths, `sbx env` combines the installed global settings with project settings. Project settings override individual values and extend lists such as `kits`. Passing explicit paths skips `~/.sbxenv.yaml` unless you name it.

The global file uses `workspace.path: ${{ env.projectDir }}` and `workspace.clone: true`. The `${{ env.fileDir }}` expression is relative to the configuration file. In the installed global file it refers to the home directory, where `~/.sbx-kits` links to this repository's `sandbox/` directory. In a project-root `sbxenv.yaml` it refers to the project directory.

Kit configuration and secrets are applied when a sandbox is created. Existing sandboxes must be recreated to pick up changes.

## Default kits

| Kit | What it provides |
| --- | --- |
| `docker.io/sbx/pi` | Pi, pinned by digest in the global configuration. |
| `sbx/pi-sessions` | Pi sessions and personal settings that stay on the host when the sandbox is removed. |
| [`pi-packages`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-packages/pi-packages.yaml) | The global Pi package `npm:@juicesharp/rpiv-ask-user-question`. |
| [`pi-prompts`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) | The `/commit` prompt template. |
| [`python`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/python/python.yaml) | Python 3 and support for virtual environments. |
| [`openrouter`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/openrouter/openrouter.yaml) | Runtime access to `openrouter.ai:443`. The API key is configured separately during [machine setup](../how-tos/set-up-a-machine.md). |

## Optional kits

| Kit | What it provides |
| --- | --- |
| [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) | The Pi extension and network destinations used to [enable web search and video analysis](../how-tos/enable-web-search.md). |
| [`pi-skills`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-skills/pi-skills.yaml) | The `documentation-writer` and `technical-writing` skills, installed with the skills.sh CLI in `~/.local/share/pi-skills/` and registered in Pi's user settings inside the sandbox. See [Install writing skills](../how-tos/install-writing-skills.md). |
| [`jekyll`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/jekyll/jekyll.yaml) | Ruby, Bundler, and a server listening on sandbox port 4000 to [preview the documentation](../how-tos/preview-documentation.md). Requires `sbx` v0.47.0 or later. |

## Project overrides

| Key | Purpose |
| --- | --- |
| `env` | Project environment variables, such as `NODE_ENV`. |
| `ports` | Sandbox-to-host port mappings. |
| `kits` | Additional kits for this project. |
| `sandboxOptions` | Sandbox resources such as `memory` and `cpus`. For a lightweight project, `memory: 4g` and `cpus: 4` are example values for a [local override file](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings), not global defaults. |

## macOS requirements

On macOS, [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) requires Apple Silicon and macOS 14 or later, but not Docker Desktop. Native dependencies in the sandbox target `linux/arm64`; host-built `node_modules` and Python virtual environments are not portable to that environment.
