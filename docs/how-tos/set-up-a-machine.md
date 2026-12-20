---
title: Set up a machine
parent: How-to guides
nav_order: 1
---

# Set up a machine for Pi and `sbx`

Set up Docker Sandboxes and the shared sandbox configuration on the host.

1. Install Git and [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) on the host. Check the [macOS requirements](../reference/sandbox-configuration.md#macos-requirements) if applicable, then sign in with `sbx login`. The sandbox kit supplies Pi.
2. Clone the [workflow repository](https://github.com/ChrisLasar/pi-sandbox-dev-workflow) to a fixed location, such as `~/dev/pi-sandbox-dev-workflow`. Check whether `~/.sbxenv.yaml` or `~/.sbx-kits` already exists before running `ln`. If either exists, review it and preserve any settings you need before replacing it with a symlink.

   Link the configuration and kits from your checkout:

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   Keep the checkout at that location so the symlinks continue to resolve. See [which files `sbx env` loads](../reference/sandbox-configuration.md#configuration-files).
3. To use Pi's `/copy` command or mouse selection, allow the sandbox to write text to the host clipboard:

   ```bash
   sbx settings set clipboard.textCopy true
   ```

   This setting applies to all local sandboxes, including those already running. Sandbox processes can now replace text on the host clipboard. When running untrusted code, check clipboard contents before pasting. In Ghostty, hold `Shift` while selecting text to use the terminal's native selection.

## Next step

The machine is set up, but Pi cannot make model requests yet. Next, [connect a model provider](./connect-a-model-provider.md) and verify the connection in Pi. After that, you can [try the workflow in a practice repository](../tutorials/first-sandbox-change.md) or [change an existing repository](./change-an-existing-repository.md).
