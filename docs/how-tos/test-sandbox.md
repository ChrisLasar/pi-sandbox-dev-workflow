---
title: Test sandbox changes
parent: How-to guides
nav_order: 3
---

# Test sandbox changes before installing them

Check a candidate sandbox configuration before installing it. Run the script on the host with the [script prerequisites](../reference/test-sandbox-script.md). The optional model check also needs the OpenRouter key from [machine setup](./set-up-a-machine.md).

## Keep the installed version stable

If you installed the configuration with [symlinks](./set-up-a-machine.md), keep the linked checkout on a known-good commit. A branch switch there changes what new sandboxes load. For example, after Pi commits to `feat/workflow-docs` in a running sandbox named `workflow-docs`, use a separate worktree on the host:

```bash
git fetch sandbox-workflow-docs
git worktree add --detach ../workflow-test sandbox-workflow-docs/feat/workflow-docs
cd ../workflow-test
```

If your checkout is not linked to the global settings, run the test from its root. Review the working files, including uncommitted edits, before running the test. The test sandbox can still use shared Pi settings, sessions, and configured credentials.

## Preview the candidate

```bash
./scripts/test-sandbox.sh --plan
```

Check for `agent: pi`, `clone: true`, a workspace ending in `/project`, and local kits under the temporary `.sbx-kits` directory. The Git remote should belong to the temporary project. A plan does not install kits or prove that Pi starts. See the [script reference](../reference/test-sandbox-script.md) for how the temporary installation bypasses your installed settings.

## Run a smoke test

```bash
./scripts/test-sandbox.sh
```

The checkout supplies the candidate files. For the Git transfer check, use the remote in the [temporary test repository](../reference/test-sandbox-script.md#temporary-files-and-names).

If you want to verify Git transfer, **copy the `git -C …` command before answering `y`**. Paste it into a second host terminal, but wait until you have created the `smoke` commit in Pi before running it. Each run uses a new path and remote.

Review the fresh plan, enter `y` and review any `sbx` approval prompts. In Pi, enter each command separately:

```text
!git status -sb
!git log -1 --oneline
!pi --version
!pi list
!cat ~/.local/share/pi-prompts/commit.md
!python3 --version
!python3 -m venv .venv && .venv/bin/python --version
```

Expect a clean `main` with `Initialize test project`, the Pi version, the package declared in [the Pi package kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-packages/pi-packages.yaml), the `/commit` template from [the prompt template kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) (type `/` to see it in the command list), and Python working both directly and in a virtual environment. Add a check specific to the change under test.

Optionally select an OpenRouter model with `/model` and send `Reply only with OK.` This uses the configured provider and may incur charges. Do not paste a key into Pi.

## Verify Git transfer (optional)

In Pi, create a disposable commit:

```text
!git switch -c smoke
!git -c user.name=Test -c user.email=test@example.invalid commit --allow-empty -m smoke
!git rev-parse HEAD
```

1. Keep Pi running and leave the full hash from `!git rev-parse HEAD` visible.
2. In the second host terminal, run the command you copied before startup. `git -C` targets the temporary repository regardless of your current directory.
3. Compare the full hash printed after the fetch with the one in Pi. A passing test looks like this (your hash will differ):

```text
Pi (HEAD):            7b2a193e04fd81c56709b4a18d362fce928ab650
Host (remote smoke):  7b2a193e04fd81c56709b4a18d362fce928ab650
```

The test passes if the fetch succeeds and both full hashes match. If a command fails, a hash is missing, or the hashes differ, keep Pi running. Verify that the fetch used this run's remote and the `smoke` branch, then retry.

If you missed the command, run `sbx --cloud=false ls` on the host. Find your `pi-test-…` sandbox and copy its **WORKSPACE** path ending in `/project`. Use that path, not the worktree. Replace the placeholder below, then copy the full `sandbox-pi-test-…` name from the remote list, including `sandbox-`:

```bash
cd '<WORKSPACE path>'
git remote
```

```bash
git fetch '<full remote name>'
git rev-parse '<full remote name>/smoke'
```

## Clean up

Exit Pi normally and confirm that the script finishes without errors. The temporary repository and its test commits are disposable. If the run fails or you interrupt it, follow the [script cleanup instructions](../reference/test-sandbox-script.md#cleanup). If you verify that no sandbox was created, remove only the printed temporary directory.

If you created the detached worktree above, return to the original checkout and run `git worktree remove ../workflow-test` after saving any edits. Only update the linked checkout once the candidate passes review and testing.
