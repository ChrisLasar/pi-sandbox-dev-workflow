---
title: Connect a model provider
parent: How-to guides
nav_order: 2
---

# Connect a model provider

Pi in the sandbox needs a model provider to answer prompts. Connecting a provider is a separate step from [setting up the machine](./set-up-a-machine.md): the machine setup installs the tools and sandbox configuration, while this page gives Pi a way to reach a model and a credential to use.

The steps below use OpenRouter because that is the provider in the documented workflow. OpenRouter is one instance of the model provider role, not a fixed part of the workflow. See [why the workflow separates this role](../explanation/adaptable-workflows.md#four-workflow-roles).

## What a provider connection consists of

Every provider connection has three parts. The OpenRouter steps that follow set up each of them.

| Part | Purpose | In this workflow |
| --- | --- | --- |
| Network access | A kit allows the sandbox to reach the provider's host at runtime. | The supplied global configuration loads the `openrouter` kit, which allows `openrouter.ai:443`. |
| Credential | An API key stored on the host as an `sbx` secret. The sandbox proxy injects the key into requests to the provider's host, while Pi only receives a placeholder. | An `OPENROUTER_API_KEY` secret scoped to `openrouter.ai`. |
| Selection in Pi | You choose the provider and a model in Pi with `/model`. | A model under the `openrouter` provider. |

To use a different provider, you replace these three parts with that provider's network destination, secret settings, and provider name. The sandbox and review steps stay unchanged. This repository does not ship a kit or steps for another provider, so check the provider's documentation for its host, key format, and required headers.

## 1. Store the OpenRouter key on the host

The network part is already in place: the supplied global configuration loads the [`openrouter` kit](../reference/kits.md), so you only add the credential.

Create a key under [OpenRouter → API Keys](https://openrouter.ai/settings/keys) and set a spending limit if needed. Store the key **on the host**:

```bash
sbx --cloud=false secret set-custom --host openrouter.ai --env OPENROUTER_API_KEY \
  --header Authorization --header X-Api-Key
```

Enter the key only at the interactive prompt. By default, the secret is available to all local sandboxes, but it is scoped to `openrouter.ai`. Pi receives a placeholder. The sandbox proxy injects the real key in the allowed `Authorization` and `X-Api-Key` headers. Keep the real key out of Pi and project configuration.

If the OpenRouter secret was registered for `Authorization` only, you can update the headers on the host without re-entering the key. Replace `<placeholder>` with the secret placeholder shown in the error message:

```bash
sbx --cloud=false secret set-custom --placeholder='<placeholder>' \
  --header Authorization --header X-Api-Key
```

If the secret was scoped to a specific sandbox, also add `--sandbox=<name>` after `set-custom`.

`sbx` applies secrets when it creates a sandbox. If you change the key or its headers, [recreate the sandbox](../reference/sandbox-configuration.md#configuration-files) to pick up the change.

## 2. Verify the connection in Pi

Start Pi in a sandbox, for example with the [practice repository](../tutorials/first-sandbox-change.md) or [your own repository](./change-an-existing-repository.md). In Pi, use `/model` to choose a model under the `openrouter` provider. This is the third part of the connection: the provider and model selection. If the key is configured on the host, you do not need `/login`.

Check the connection with a short prompt that contains no project data, such as "Reply only with OK." A reply confirms that Pi can reach the provider through the sandbox proxy. The prompt uses the configured provider and may incur charges. Do not paste a key into Pi.

## Related tasks

- [Change an existing repository](./change-an-existing-repository.md)
