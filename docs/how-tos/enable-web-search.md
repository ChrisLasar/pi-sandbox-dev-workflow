---
title: Enable web search in Pi
parent: How-to guides
nav_order: 5
---

# Enable web search in Pi

Enable search for one project with the [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) kit. Before creating a sandbox, add the kit to `kits` in the project's `sbxenv.yaml`. If the file does not exist, create it at the project root. Use the absolute path to the kit under your host home directory:

```yaml
schemaVersion: "1"
kits:
  - /Users/YOUR-NAME/.sbx-kits/pi-web-access
```

[Plan and start a new sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). Before approving the plan, check that it lists `pi-web-access`. In Pi, ask for a web search using a public query and check that the result contains source links. The kit allows Exa's MCP endpoint and DuckDuckGo's HTML endpoint. See the [package documentation](https://pi.dev/packages/pi-web-access) for provider selection and credential requirements.

## Enable YouTube video analysis

For Gemini-backed video analysis, store the key on the host before creating the sandbox:

```bash
sbx --cloud=false secret set-custom --host generativelanguage.googleapis.com --env GEMINI_API_KEY --header x-goog-api-key
```

Enter the key only at the interactive prompt. If you already started your sandbox, [recreate it to pick up the new secret](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). The kit permits access to Gemini and the listed YouTube hosts. Local frame extraction requires installing `yt-dlp` and `ffmpeg` separately.

## Network access and data

The kit permits the listed destinations for the whole sandbox. Grant additional access only when a task needs a destination outside that list. Keep confidential data out of queries, video URLs, and prompts sent to providers. Check the provider's pricing before making requests that can incur charges.
