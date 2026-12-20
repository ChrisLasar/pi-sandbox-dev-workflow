---
title: Sandbox test script
parent: Reference
nav_order: 2
---

# Sandbox test script

```text
./scripts/test-sandbox.sh [--plan]
```

[`scripts/test-sandbox.sh`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/scripts/test-sandbox.sh) runs on the host. It requires Bash, Git, a local `sbx` installation, and a Docker login. It reads the working copies of `sbxenv.global.yaml` and `sandbox/` at the root of the checkout containing the script, including uncommitted changes. The script skips the candidate's project overrides and leaves the installed global configuration in place.

| Invocation | Usage | Result |
| --- | --- | --- |
| No option (default) | Run the smoke test. | Prints the plan and asks whether to start Pi. Accept with `y` or `Y`. |
| `--plan` | Inspect the resolved configuration only. | Prints the plan without installing kits or starting Pi. |

The script rejects any other arguments with exit status `2`. Every `sbx` call uses `--cloud=false`.

## Temporary files and names

The script creates a temporary directory under `TMPDIR` (or `/tmp` if unset or empty). It copies the candidate global file to `sbxenv.yaml` and the kit directory to `.sbx-kits/`. It checks for the `pi-packages`, `pi-prompts`, `python`, and `openrouter` kit files.

Under `project/`, the script initializes a separate Git repository on `main` with the commit `Initialize test project`.

The script passes two explicit environment paths instead of using the installed defaults. The first is the project file, which contains only the schema version and sets the project directory through its location. The second is the copied global file, which resolves the kit paths relative to the temporary directory.

The sandbox name starts with `pi-test-`. Its `sandbox-pi-test-…` remote belongs to the temporary project.

## Cleanup

The script removes the temporary directory on exit before startup, including in `--plan` mode or if you decline the prompt. After a successful `sbx env run`, it force-removes the sandbox and then deletes the temporary directory. If startup or cleanup fails or the run is interrupted after approval, use the recovery command printed before startup.

For the expected results and the optional Git transfer check, see [Test sandbox changes](../how-tos/test-sandbox.md).
