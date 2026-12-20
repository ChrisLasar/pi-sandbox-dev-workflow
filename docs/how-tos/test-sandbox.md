---
title: Test sandbox changes
nav_order: 4
---

# Test sandbox changes before installing them

Run [test-sandbox.sh](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/scripts/test-sandbox.sh) on the **host**, not inside the Pi sandbox that developed the change. You need Bash, Git, a local `sbx` installation and a Docker login. See [machine setup](./set-up-a-machine.md) for the optional OpenRouter check. You do not need to install the candidate configuration globally.

## Keep the installed version stable

The documented installation uses **symlinks**. Switching branches in the linked checkout changes what future sandboxes load, even without an installation step. Keep that checkout on a known-good commit. For example, after Pi commits to `feat/workflow-docs` in a running sandbox named `workflow-docs`, use a separate worktree on the host:

```bash
git fetch sandbox-workflow-docs
git worktree add --detach ../workflow-test sandbox-workflow-docs/feat/workflow-docs
cd ../workflow-test
```

If your checkout is not linked to the global settings, you can test directly from its root. The script reads the working files, including uncommitted edits. Review configuration and kit changes before running them: a disposable workspace does not isolate host commands, shared Pi settings, sessions or globally configured credentials.

## Preview the candidate

```bash
./scripts/test-sandbox.sh --plan
```

The script copies [the global template](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) and [kits](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/tree/main/sandbox) into a temporary directory and creates a small Git repository with an initial commit. Two explicit environment paths bypass the installed defaults. The first file sets the project directory and contains only the schema version. The second resolves its kit paths relative to the temporary installation. This tests the global defaults, not optional project overrides.

Check for `agent: pi`, `clone: true`, a workspace ending in `/project`, and local kits under the temporary `.sbx-kits` directory. The Git remote should belong to the temporary project. A plan does not install kits or prove that Pi starts. Preview mode removes the temporary files on exit.

## Run a smoke test

```bash
./scripts/test-sandbox.sh
```

**The worktree is not the test repository.** The worktree supplies the configuration. The script creates a separate temporary Git repository on the host, and Pi works in a clone of that temporary repository. Only the temporary repository has the test sandbox remote.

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

**1. Identify the expected hash in Pi.** Keep the full commit hash printed by `!git rev-parse HEAD` visible, not the short ID in the commit summary. Leave Pi running.

**2. Get the actual hash on the host.** In the second host terminal, run the command you copied before startup. You can stay in `workflow-test` or any other directory: `git -C` targets the temporary repository for both commands. Look for the full hash printed by `git rev-parse` after the fetch messages.

**3. Compare the two hashes.** Example of a passing test (your hash will differ):

```text
Pi (HEAD):            7b2a193e04fd81c56709b4a18d362fce928ab650
Host (remote smoke):  7b2a193e04fd81c56709b4a18d362fce928ab650
```

- **PASS:** The fetch succeeded and both full hashes match exactly. The host fetched the same commit you created in Pi. No push is needed.
- **FAIL:** A command failed, a hash is missing, or the hashes differ. Keep Pi running and check that you fetched the `smoke` branch from this run’s sandbox remote before retrying.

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

Exit Pi normally. The script force-removes the named test sandbox and deletes the temporary project, including all test commits. If startup or cleanup fails or you interrupt the run, use the recovery command printed before Pi started. If no sandbox was created, verify that first and remove only the printed temporary directory.

If you created the detached worktree above, return to the original checkout and run `git worktree remove ../workflow-test` after saving any edits. Only update the linked checkout once the candidate passes review and testing.
