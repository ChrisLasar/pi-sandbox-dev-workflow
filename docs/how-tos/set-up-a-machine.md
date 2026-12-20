---
title: Set up a machine
nav_order: 2
render_with_liquid: false
---

# Set up a machine for Pi and `sbx`

Do this once on each machine. Then you can [change an existing repository with Pi](./change-an-existing-repository.md).

1. Install Git and [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) on the host, then sign in to Docker with `sbx login`. You do not need to install Pi on the host.
2. Create a key under [OpenRouter → API Keys](https://openrouter.ai/settings/keys) and set a spending limit if needed. Store the key **on the host**:

   ```bash
   sbx --cloud=false secret set-custom --host openrouter.ai --env OPENROUTER_API_KEY \
     --header Authorization --header X-Api-Key
   ```

   Enter the key only at the interactive prompt. By default, the secret is available to all local sandboxes, but it is scoped to `openrouter.ai`. Pi receives only a placeholder. The proxy replaces it in the allowed `Authorization` and `X-Api-Key` headers. Anthropic models accessed through OpenRouter in particular need the latter. Do not store the real key in Pi or the project configuration. Sandboxes pick up secrets when they are created, so recreate any existing sandbox that needs the new secret.

   If the OpenRouter secret was registered for `Authorization` only, you can update the headers on the host without re-entering the key. Replace `<placeholder>` with the secret placeholder shown in the error message:

   ```bash
   sbx --cloud=false secret set-custom --placeholder='<placeholder>' \
     --header Authorization --header X-Api-Key
   ```

   If the secret was scoped to a specific sandbox, also add `--sandbox=<name>` after `set-custom`.
3. Clone this repository to a fixed location, such as `~/dev/pi-sandbox-dev-workflow`, and symlink the global configuration and kits:

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   `sbx env` loads `~/.sbxenv.yaml` automatically when you do not specify a path. The kit paths use `${{ env.fileDir }}`, which resolves to the directory containing the configuration file in your home directory. Keep the symlinks there rather than replacing them with copies. Kit changes take effect when a sandbox is created.
4. Allow the sandbox to write text to the host clipboard so Pi's `/copy` command and mouse selection work:

   ```bash
   sbx settings set clipboard.textCopy true
   ```

   This setting applies to all local sandboxes, including those already running. Sandbox processes can now replace text on the host clipboard. When running untrusted code, check clipboard contents before pasting. In Ghostty, hold `Shift` while selecting text to use the terminal's native selection.
