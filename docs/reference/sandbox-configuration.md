---
title: Sandbox configuration
parent: Reference
nav_order: 1
render_with_liquid: false
---

# Sandbox configuration

The repository's global file selects Pi and clone mode. The project file is optional and adds settings for one repository.

## Configuration files

| Source in this repository | Where `sbx` reads it | Purpose |
| --- | --- | --- |
| [`sbxenv.global.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) | `~/.sbxenv.yaml` via a symlink | Selects the Pi agent, enables clone mode, and loads kits. |
| [`sbxenv.project.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) | Optional `sbxenv.yaml` in the project root | Provides examples for project-specific overrides. |

Without path arguments, `sbx env` combines the installed global settings with project settings. Project settings override individual values and extend lists such as `kits`. When you pass paths explicitly, `sbx env` skips `~/.sbxenv.yaml` unless you include it. See the [Docker environment file reference](https://docs.docker.com/ai/sandboxes/configuration/environment-files/).

| Global key | Value | Usage |
| --- | --- | --- |
| `schemaVersion` | `"1"` | Selects the environment file schema. |
| `agent` | `pi` | Selects Pi for the interactive session. |
| `workspace.path` | `${{ env.projectDir }}` | Uses the repository directory as the workspace. |
| `workspace.clone` | `true` | Gives the sandbox a separate clone. |
| `kits` | [Kits](./kits.md) | Loads the listed kits. |

`${{ env.fileDir }}` resolves relative to each configuration file. For `~/.sbxenv.yaml` it resolves to the home directory, where `~/.sbx-kits` links to `sandbox/` in this repository. For a project-root `sbxenv.yaml`, it resolves to the project directory.

`sbx` applies kit configuration and secrets when it creates a sandbox. Recreate the sandbox to pick up changes to those settings.

## Project overrides

The project template enables only `schemaVersion: "1"`. Its other entries are commented-out examples.

| Key | Template example | Usage |
| --- | --- | --- |
| `env` | `NODE_ENV: development` | Set environment variables for the project. |
| `ports` | `sandbox: 5173`, `host: 5173` | Map a sandbox port to a host port. |
| `kits` | `pi-web-access`, `pi-skills`, a project-specific kit | Load kits for the project. |
| `sandboxOptions` | `memory: 4g`, `cpus: 4` | Set sandbox resources. See [personal settings](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings) for a local override file. |

## macOS requirements

On macOS, [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) requires Apple Silicon and macOS 14 or later, but not Docker Desktop. Native dependencies in the sandbox target `linux/arm64`; host-built `node_modules` and Python virtual environments are not portable to that environment.

## Host clipboard access

The `clipboard.textCopy` key is a host `sbx` setting, not part of the environment files above. Set it to let sandbox processes write text to the host clipboard, which enables Pi's `/copy` command and mouse selection:

```bash
sbx settings set clipboard.textCopy true
```

The setting applies to all local sandboxes, including those already running. Sandbox processes can then replace text on the host clipboard. When running untrusted code, check clipboard contents before pasting. In Ghostty, hold `Shift` while selecting text to use the terminal's native selection.
