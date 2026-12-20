---
title: Enable web search in Pi
parent: How-to guides
nav_order: 5
---

# Enable web search in Pi

Add the [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) mixin to the `kits` list in the project's `sbxenv.yaml`. If the file doesn't exist, create it at the project root. Use the absolute path to the kit in your home directory, for example:

```yaml
schemaVersion: "1"
kits:
  - /Users/YOUR-NAME/.sbx-kits/pi-web-access
```

Check that the plan lists the kit in addition to the global kits, then [create a new sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). The kit installs [`pi-web-access`](https://pi.dev/packages/pi-web-access) and lists the allowed network destinations. Exa works without a key by default. To use DuckDuckGo, select it explicitly as the provider or configure it in `searchRouting`. Private GitHub content requires the appropriate credentials.

For YouTube video analysis, also store a Gemini API key on the host and recreate the sandbox:

```bash
sbx secret set-custom --host generativelanguage.googleapis.com --env GEMINI_API_KEY --header x-goog-api-key
```

Enter the key only at the interactive prompt. The secret is available to all local sandboxes by default, but is scoped to the Gemini host. Inside the sandbox, only a placeholder is visible. Extracting frames from YouTube videos also needs `yt-dlp`, `ffmpeg`, and possibly network access to additional video hosts. The kit does not install those tools.

Network permissions apply to the entire sandbox. Search queries, as well as video URLs and prompts used for video analysis, are sent to external providers. Do not include confidential information and be aware of possible charges. Fetching pages from other domains, accessing other GitHub destinations, or using other search providers may require more network permissions. Exa with an API key also uses a different endpoint from the one already allowed. Grant access to additional destinations only when needed. Test the search with a public, innocuous query.
