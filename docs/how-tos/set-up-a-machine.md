---
title: Set up a machine
parent: How-to guides
nav_order: 1
---

# Set up a machine for Pi and `sbx`

Set up the host for the documented workflow. The sections follow the workflow's four roles (see [Why keep the workflow adaptable](../explanation/adaptable-workflows.md#four-workflow-roles)): each section installs or configures what that role needs on the host.

## Agent harness: Pi

The sandbox kit supplies Pi, so there is nothing to install on the host for this role. You start Pi inside the sandbox once the machine is set up.

## Isolation mechanism: Docker Sandboxes

1. Install [Docker Sandboxes (`sbx`)](https://docs.docker.com/ai/sandboxes/install/) on the host. Check the [macOS requirements](../reference/sandbox-configuration.md#macos-requirements) if applicable, then sign in with `sbx login`.
2. Prepare the sandbox configuration. Use the repository's environment files as they are, adapt them, or create your own configuration. To use the repository's files, clone the [workflow repository](https://github.com/ChrisLasar/pi-sandbox-dev-workflow) to a fixed location, such as `~/dev/pi-sandbox-dev-workflow`. Check whether `~/.sbxenv.yaml` or `~/.sbx-kits` already exists before running `ln`. If either exists, review it and preserve any settings you need before replacing it with a symlink.

   ```bash
   ln -s ~/dev/pi-sandbox-dev-workflow/sbxenv.global.yaml ~/.sbxenv.yaml
   ln -s ~/dev/pi-sandbox-dev-workflow/sandbox ~/.sbx-kits
   ```

   If you use these symlinks, keep the checkout at that location so they continue to resolve. See [which files `sbx env` loads](../reference/sandbox-configuration.md#configuration-files).

## Model provider

After this setup, [connect a model provider](./connect-a-model-provider.md) to store the provider key on the host and verify the connection in Pi. You can replace the provider later without changing the sandbox setup or the review step.

## Review: Git

Install Git on the host. The review step runs outside the sandbox: you fetch the agent's commits back to your host repository, inspect them locally, and push from the host.

## Next step

With the machine set up and a model provider connected, you can [try the workflow in a practice repository](../tutorials/first-sandbox-change.md) or [change an existing repository](./change-an-existing-repository.md).
