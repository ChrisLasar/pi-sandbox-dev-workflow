---
title: Install skills in Pi
parent: How-to guides
nav_order: 6
render_with_liquid: false
---

# Install skills in Pi

Use the [`pi-skills`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-skills/pi-skills.yaml) kit to install GitHub skills with the [skills.sh CLI](https://skills.sh/docs/cli). The kit installs the configured skills in `~/.local/share/pi-skills/` inside the sandbox and registers that directory in Pi's user settings. It leaves the shared `~/.agents/skills/` directory untouched.

Review each skill and the kit's install commands before enabling them: skills contain instructions that the agent follows with its normal permissions. Use `npx skills add https://github.com/OWNER/REPO --list` to inspect the skills in a repository before adding them.

## 1. Enable the kit and list skills

On the host, add the kit to the `kits` list in the project's `sbxenv.yaml`. If the file doesn't exist, create it at the project root. Use the absolute path to the kit under your host home directory and list your skills under `args.skills`:

```yaml
schemaVersion: "1"
kits:
  - source: /Users/YOUR-NAME/.sbx-kits/pi-skills
    args:
      skills: |
        OWNER/REPO:SKILL
        OTHER-OWNER/OTHER-REPO:OTHER-SKILL
```

Each entry uses `owner/repo:skill` for a GitHub repository. Separate entries with spaces, commas, or newlines, and give every entry a distinct skill name because the kit installs all skills into `~/.local/share/pi-skills/`. Do not put `#` comments inside a multiline YAML string, because YAML treats them as part of the value and validation rejects them.

If you omit `args.skills` (for example, `- /Users/YOUR-NAME/.sbx-kits/pi-skills`), the kit installs its default list: `github/awesome-copilot:documentation-writer` and `riekelt/technical-writer:technical-writing`. Because `args.skills` replaces the default list, include any default entries you want to keep.

Leave the global configuration unchanged. The kit needs network access to the npm registry and GitHub while the sandbox is being created. It disables skills.sh CLI telemetry.

## 2. Create and check the sandbox

[Plan and start a new sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). Before approving the plan, check that it lists `pi-skills`.

In Pi, verify each installed skill file, replacing `<skill>` with each skill name from your list:

```text
!ls ~/.local/share/pi-skills/<skill>/SKILL.md
```

Check that Pi offers `/skill:<skill>` in slash-command completion.

## 3. Update the skill list or source

Recreate the sandbox to apply changes to `args.skills`.

To change the default list itself, copy the kit into your project and update `args.skills.default`. For skill sources outside GitHub, adapt the copy's install network policy and `npx skills add` command.
