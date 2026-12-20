---
title: Set up a machine
parent: How-to guides
nav_order: 1
---

# Set up a machine for Pi and `sbx`

Set up Docker Sandboxes, OpenRouter, and the shared sandbox configuration on the host. After setup, you can [try the workflow in a practice repository](../tutorials/first-sandbox-change.md) or [change an existing repository](./change-an-existing-repository.md).

1. Install Git and [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) on the host. Check the [macOS requirements](../reference/sandbox-configuration.md#macos-requirements) if applicable, then sign in with `sbx login`. The sandbox kit supplies Pi.
2. Create a key under [OpenRouter → API Keys](https://openrouter.ai/settings/keys) and set a spending limit if needed. Store the key **on the host**:

   ```bash
   sbx --cloud=false secret set-custom --host openrouter.ai --env OPENROUTER_API_KEY \
     --header Authorization --header X-Api-Key
   ```

   Enter the key only at the interactive prompt. By default, the secret is available to all local sandboxes, but it is scoped to `openrouter.ai`. Pi receives a placeholder. The sandbox proxy injects the real key in the allowed `Authorization` and `X-Api-Key` headers. Keep the real key out of Pi and project configuration. See [when settings take effect](../reference/sandbox-configuration.md#configuration-files) before reusing a sandbox.

   If the OpenRouter secret was registered for `Authorization` only, you can update the headers on the host without re-entering the key. Replace `<placeholder>` with the secret placeholder shown in the error message:

   ```bash
   sbx --cloud=false secret set-custom --placeholder='<placeholder>' \
     --header Authorization --header X-Api-Key
   ```

   If the secret was scoped to a specific sandbox, also add `--sandbox=<name>` after `set-custom`.
3. Clone the [workflow repository](https://github.com/ChrisLasar/pi-sandbox-dev-workflow) to a fixed location, such as `~/dev/pi-sandbox-dev-workflow`. Check whether `~/.sbxenv.yaml` or `~/.sbx-kits` already exists before running `ln`. If either exists, review it and preserve any settings you need before replacing it with a symlink.

   Link the configuration and kits from your checkout:

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   Keep the checkout at that location so the symlinks continue to resolve. See [which files `sbx env` loads](../reference/sandbox-configuration.md#configuration-files).
4. To use Pi's `/copy` command or mouse selection, allow the sandbox to write text to the host clipboard:

   ```bash
   sbx settings set clipboard.textCopy true
   ```

   This setting applies to all local sandboxes, including those already running. Sandbox processes can now replace text on the host clipboard. When running untrusted code, check clipboard contents before pasting. In Ghostty, hold `Shift` while selecting text to use the terminal's native selection.
