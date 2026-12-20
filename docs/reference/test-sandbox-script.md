---
title: Sandbox test script
parent: Reference
nav_order: 2
---

# Sandbox test script

```text
./scripts/test-sandbox.sh [--plan]
```

[`scripts/test-sandbox.sh`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/scripts/test-sandbox.sh) runs on the host. It requires Bash, Git, a local `sbx` installation, and a Docker login. It reads `sbxenv.global.yaml` and `sandbox/` from the checkout containing the script, including uncommitted changes. It does not read the candidate's optional project overrides or install the candidate globally.

| Invocation | Behavior |
| --- | --- |
| `--plan` | Prints the resolved environment without installing kits or starting Pi. Removes temporary files on exit. |
| No option | Prints the plan and asks for confirmation. On confirmation, starts Pi in the test sandbox. After a normal exit, force-removes the sandbox and deletes the temporary project. If startup or cleanup is interrupted, the paths are available for the printed recovery command. |

## Temporary files and names

The script creates a temporary directory under `TMPDIR` (or `/tmp` if unset), copies the candidate global file to `sbxenv.yaml`, and copies the kits to `.sbx-kits/`. It creates a separate Git repository at `project/` on branch `main` with the commit `Initialize test project`.

The script passes two explicit environment paths instead of using the installed defaults. The first is the project file, which contains only the schema version and sets the project directory through its location. The second is the copied global file, which resolves the kit paths relative to the temporary directory.

The generated sandbox name starts with `pi-test-`. The remote starts with `sandbox-pi-test-` and belongs to the temporary project, not the checkout containing the script.

For the expected results and the optional Git transfer check, see [Test sandbox changes](../how-tos/test-sandbox.md).
