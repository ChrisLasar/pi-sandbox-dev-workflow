---
title: Install writing skills in Pi
parent: How-to guides
nav_order: 6
render_with_liquid: false
---

# Install writing skills in Pi

Use the optional [`pi-skills`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-skills/pi-skills.yaml) kit to install these skills with the [skills.sh CLI](https://skills.sh/docs/cli):

- `documentation-writer` from [`github/awesome-copilot`](https://github.com/github/awesome-copilot)
- `technical-writing` from [`riekelt/technical-writer`](https://github.com/riekelt/technical-writer)

The kit installs both skills globally for Pi in `~/.agents/skills/`. Review the skills and the kit's install commands before enabling them: skills contain instructions that the agent follows with its normal permissions.

## 1. Enable the kit

On the host, add the kit to the `kits` list in the project's `sbxenv.yaml`. If the file doesn't exist, create it at the project root. Use the absolute path to the kit in your home directory, for example:

```yaml
schemaVersion: "1"
kits:
  - /Users/YOUR-NAME/.sbx-kits/pi-skills
```

Leave the global configuration unchanged. The kit needs network access to the npm registry, GitHub, and skills.sh while the sandbox is being created.

## 2. Create and check the sandbox

Check that the plan lists `pi-skills` in addition to the global kits, then [create a new sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). An existing sandbox will not pick up the new kit.

In Pi, verify both installed files:

```text
!ls ~/.agents/skills/documentation-writer/SKILL.md
!ls ~/.agents/skills/technical-writing/SKILL.md
```

You can also list the skills and their sources with `!npx skills list --global`. Pi loads the skills from the global skills directory when it starts.

To use different skills, copy the kit into your project, review the source with `npx skills add <source> --list`, and replace the `npx skills add` commands. Add network permissions for any additional source hosts.
