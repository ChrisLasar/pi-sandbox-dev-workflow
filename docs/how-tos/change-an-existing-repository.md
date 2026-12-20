---
title: Change an existing repository
nav_order: 3
render_with_liquid: false
---

# Change an existing repository with Pi

Pi works in a local `sbx` sandbox in clone mode. Your host checkout stays unchanged until you bring the changes over with Git. You review the changes in VS Code and push them to GitHub yourself.

Before you start, [set up your machine for Pi and `sbx`](./set-up-a-machine.md).

## How the Git repositories fit together

```mermaid
sequenceDiagram
    actor User
    participant GitHub as GitHub (origin)
    participant Host as Host repository
    participant Sandbox as Sandbox clone

    Note over GitHub,Host: GitHub and the host repository already exist
    User->>Host: Prepare the base branch
    opt Update remote-tracking refs
        Host->>GitHub: git fetch origin
        GitHub-->>Host: Commits and remote-tracking refs
    end
    User->>Host: sbx env run --name <my-change>
    Host->>Sandbox: Create a sandbox and a separate clone
    Note over Host: sbx configures the sandbox remote
    User->>Sandbox: Give Pi the task
    Sandbox->>Sandbox: Edit and commit files
    User->>Host: git fetch sandbox-<my-change>
    Host->>Sandbox: Fetch commits and branch refs
    Sandbox-->>Host: Committed changes
    User->>Host: git switch: check out a local branch
    User->>Host: Review changes and run git push
    Host->>GitHub: Push the branch
    User->>Host: sbx stop and sbx env rm
    Host->>Sandbox: Remove the sandbox and its clone
    Note over Host: The sandbox remote is removed; the local branch stays
    Note over GitHub: The pushed branch stays
```

- **GitHub and host:** The GitHub repository and your host repository exist independently of the sandbox. Both survive sandbox removal. `origin` usually points to the GitHub repository; it is a remote configuration, not another local copy. `git fetch origin` updates remote-tracking refs without updating your local `main` branch.
- **Sandbox:** On first launch, `sbx env run` creates a separate clone of the host repository. Pi edits and commits there. Changes are not automatically synced between the host and sandbox. Restarting an existing sandbox reuses its clone. The clone inherits network remotes such as `origin` by default, but in this workflow you push only from the host.
- **Sandbox remote:** On creation, `sbx` configures `sandbox-<my-change>` in the host repository. This remote points to the clone; it is not another working directory. `git fetch` transfers commits and updates remote-tracking refs without changing files in the host working tree. `git switch` creates and checks out the local branch. Only `git push` sends the branch to GitHub.
- **Cleanup:** `sbx stop` stops the sandbox without deleting its clone. The sandbox remote is unavailable until you restart the sandbox. `sbx env rm` removes the sandbox, clone, and sandbox remote. First make sure all commits you need are on a local branch: commits that exist only in the sandbox and uncommitted changes are lost when you remove it. The host branch and commits pushed to GitHub are unaffected.

**Important:** Uncommitted host changes are not copied into the clone. However, the host repository is also mounted read-only at `/run/sandbox/source`, where the sandbox can read uncommitted files. The clone is not a Git worktree linked to the host repository.

## 1. Prepare the base branch

Open a terminal at the root of the Git repository on the host. Use `git status` to check that you are on the intended base branch, and update it if needed. The examples use `main`. If Pi needs any uncommitted changes as a starting point, commit them on the base branch before creating the sandbox.

## 2. Create the sandbox and start Pi

The global configuration in [`sbxenv.global.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.global.yaml) applies to every project automatically. Project-specific settings are optional. If needed, copy [`sbxenv.project.yaml`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sbxenv.project.yaml) to `sbxenv.yaml` in the project root and add only what the project needs (for example, `env`, `ports`, extra `kits`, or `sandboxOptions`). Project settings override individual global values and extend lists such as `kits`.

Replace `<my-change>`, including the angle brackets, with your sandbox name in every command, for example `login-form`. Run the commands on the host from the project root **without a path argument**. An explicit path skips `~/.sbxenv.yaml`:

```bash
sbx env plan --name <my-change>
sbx env run --name <my-change>
```

Check the plan before approving it: it must show `clone: true`. The global configuration sets up Pi sessions, packages, prompt templates, Python, and OpenRouter access. Pi sessions and personal settings stay on the host when the sandbox is removed. The [local kits](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/tree/main/sandbox) list the packages they install and the network destinations they allow. Install project dependencies in the sandbox using the versions and lockfiles the project specifies.

Kit configuration and secrets are applied at creation time. To change them, use a new sandbox name or fetch all needed commits to the host first and recreate the sandbox (see step 4).

`sbx env run` starts Pi directly. Use `/model` to pick a model **under the `openrouter` provider**. If the key is configured on the host, you do not need `/login`. Check the connection with a short prompt that contains no project data, such as “Reply only with OK.”

See the optional notes on [web search](#enable-web-search-in-pi), [web previews](#open-a-web-preview), and [Apple Silicon](#apple-silicon) below.

## 3. Make the change in the sandbox

Give Pi the goal and acceptance criteria. For example, add these instructions to your prompt:

> Create the Git branch `feat/<my-change>` from `main`. Make only the requested change, update the affected documentation, and run the relevant checks. Report what you checked and what remains unverified. Do not push to GitHub.

### Commit in the sandbox

Stay in the running Pi session. Ask Pi to commit for you or run Git yourself.

**Ask Pi:** Enter `/commit`. The [prompt template kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-prompts/pi-prompts.yaml) expands it to the following instruction (in German), or you can type it yourself:

> Check `git status` and the diff. Stage only the files for this change and commit them. Tell me the branch name and commit hash. Do not push to GitHub.

**Commit yourself:** Enter the following lines one at a time in Pi. The `!` prefix runs a command directly in the sandbox instead of sending it to the model. Check with `git status` that you are on `feat/<my-change>`. Replace `path/to/file` with the actual path and use `git diff --cached` before committing to check that only the intended changes are staged.

```text
!git status
!git diff
!git add -- path/to/file
!git diff --cached
!git commit -m "Describe the change briefly"
!git log -1 --oneline
```

The commit exists only in the sandbox clone for now. Bring it over to the host in the next step.

## 4. Fetch and review the result on the host

Keep the sandbox running. Fetch the branch from a terminal **on the host**, not in the sandbox:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change> sandbox-<my-change>/feat/<my-change>
```

The local branch must not already exist. `--no-track` prevents it from using the short-lived sandbox remote as its upstream. `git fetch` transfers only committed changes.

Compare the branch with `main` in VS Code (see below) and rerun the checks needed to validate the change.

### Compare the branch with `main` in VS Code

1. Open **Source Control** in VS Code and right-click the tip commit of `feat/<my-change>` in the **Source Control Graph**.
2. Choose **Compare with...** and select `main` (local branch) or `origin/main` (remote-tracking branch). If needed, run `git fetch origin` first to update the remote-tracking branch. This does not update local `main`.
3. The multi-file diff shows changes since the common ancestor (merge base). The comparison does not switch branches or change working files.

Avoid **Compare with Merge Base** here: VS Code infers the base from the branch's source and may compare with the sandbox remote instead of `main`.

## 5. Decide what to do after review

| What do you want to do? | Next step |
| --- | --- |
| Have Pi revise the change after a test or review. | [Revise the same branch](#revise-the-same-branch), even before the first push. |
| Send the finished change to GitHub. | [Push the feature branch](#push-the-feature-branch). |
| Have Pi build on a change already in local `main`. | [Continue from `main` in the same sandbox](#continue-from-main-in-the-same-sandbox). |
| Remove the sandbox. | [Clean up](#6-clean-up). |

### Revise the same branch

**In Pi:** Ask Pi to make the revisions on `feat/<my-change>` and commit as in step 3. Keep the sandbox running.

**On the host:** Use `git status` to check that the working tree is clean. Save any uncommitted changes first. The branch from step 4 already exists, so update it rather than creating it again:

```bash
git fetch sandbox-<my-change>
git switch feat/<my-change>
git merge --ff-only sandbox-<my-change>/feat/<my-change>
```

`fetch` gets the new commits, and `merge` updates the working files. Review and test the new version as in step 4. Repeat as needed or push the reviewed branch.

### Push the feature branch

**On the host:** Push the reviewed branch for the first time with:

```bash
git push -u origin feat/<my-change>
```

After that, `git push` is enough on this branch. Open a pull request if needed. If you do not expect more changes, [clean up](#6-clean-up).

### Continue from `main` in the same sandbox

After a merge on the host, Pi is still on the old branch. Fetch the host's local `main` into the sandbox first. This works without pushing or accessing GitHub from inside the sandbox.

**1. On the host: check the base branch**

Use `git status` to confirm that `main` is checked out and the working tree is clean. Use `git log -1 --oneline` to verify that it contains the commit you expect. If the pull request was merged on GitHub, update your local `main` first.

**2. In Pi: create a branch from the host's `main`**

Enter the commands one at a time in Pi. Use `!git status` to check that you are still on the previous feature branch. Save any uncommitted changes before continuing.

```text
!git fetch /run/sandbox/source main
```

Only if the fetch succeeds does `FETCH_HEAD` now refer to the host's `main`. Compare it with the current sandbox branch:

```text
!git diff FETCH_HEAD HEAD
```

Investigate unexpected differences so you do not leave out a needed change. Before the next fetch, create a new branch with an unused name:

```text
!git switch -c feat/<my-change>-follow-up FETCH_HEAD
```

The old branch stays intact. Even after a squash merge, the follow-up starts from the history of `main` rather than the old individual commits. Have Pi work and commit on the new branch. Keep the sandbox running.

**3. On the host: fetch and review the follow-up**

Repeat step 4 with the new branch. The sandbox name stays the same. From a clean working tree, run:

```bash
git fetch sandbox-<my-change>
git switch --no-track -c feat/<my-change>-follow-up sandbox-<my-change>/feat/<my-change>-follow-up
```

Compare the follow-up with `main` in VS Code and test it. If everything looks good, use the process your project requires:

- **Pull request:** Push with `git push -u origin feat/<my-change>-follow-up` and open a pull request. Use this option if direct pushes to `main` are blocked.
- **Merge directly into `main`:** Check that local `main` is up to date. Switch to it with `git switch main`, then run `git merge --ff-only feat/<my-change>-follow-up`. If the merge succeeds, test again and push it yourself with `git push origin main`.

### If `git merge --ff-only` fails

The target branch stays unchanged. Check whether new commits were made independently on the host, in the sandbox, or on GitHub. Decide how to integrate those changes before pushing.

## 6. Clean up

Once all the commits you need are on the host and you are done with the sandbox, stop it with `sbx stop <my-change>` and remove the environment with `sbx env rm --name <my-change>`. Run both commands from the project root without a path argument. This also removes the sandbox remote.

For more details, see the [Docker documentation on clone mode](https://docs.docker.com/ai/sandboxes/workflows/git/#clone-mode).

## Optional notes

### Enable web search in Pi

Add the [`pi-web-access`](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/pi-web-access/pi-web-access.yaml) mixin to the project's `sbxenv.yaml`. Replace the path with the absolute path to the kit in your home directory. In the project file, `${{ env.fileDir }}` refers to the project directory:

```yaml
schemaVersion: "1"
kits:
  - /Users/YOUR-NAME/.sbx-kits/pi-web-access
```

Check that `sbx env plan --name <my-change>` lists the kit in addition to the global kits, then create a new sandbox. The kit installs [`pi-web-access`](https://pi.dev/packages/pi-web-access) and lists the allowed network destinations. Exa works without a key by default. To use DuckDuckGo, select it explicitly as the provider or configure it in `searchRouting`. Private GitHub content requires the appropriate credentials.

For YouTube video analysis, also store a Gemini API key on the host and recreate the sandbox:

```bash
sbx secret set-custom --host generativelanguage.googleapis.com --env GEMINI_API_KEY --header x-goog-api-key
```

Enter the key only at the interactive prompt. The secret is available to all local sandboxes by default, but is scoped to the Gemini host. Inside the sandbox, only a placeholder is visible. Extracting frames from YouTube videos also needs `yt-dlp`, `ffmpeg`, and possibly network access to additional video hosts. The kit does not install those tools.

Network permissions apply to the entire sandbox. Search queries, as well as video URLs and prompts used for video analysis, are sent to external providers. Do not include confidential information and be aware of possible charges. Fetching pages from other domains, accessing other GitHub destinations, or using other search providers may require more network permissions. Exa with an API key also uses a different endpoint from the one already allowed. Grant access to additional destinations only when needed. Test the search with a public, innocuous query.

### Open a web preview

Start the development server in the sandbox so it listens on `0.0.0.0`, for example with `npm run dev -- --host 0.0.0.0` for Vite. With the sandbox running, publish the port on the host:

```bash
sbx port publish <my-change> 127.0.0.1:5173:5173
```

Open `http://127.0.0.1:5173` in your browser. Change the port number to match your project.

### Apple Silicon

On a Mac, [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/install/) requires Apple Silicon and macOS 14 or later, but not Docker Desktop. The OpenRouter model runs remotely. Local resources go mainly to the sandbox, VS Code, and builds or tests.

Start with the defaults. If memory pressure stays high, stop unused sandboxes first. For a new sandbox running a lightweight project, try `sandboxOptions.memory: 4g` and `sandboxOptions.cpus: 4` in a [local override file](https://docs.docker.com/ai/sandboxes/configuration/environment-files/#combine-team-defaults-and-personal-settings) if needed. For native dependencies, use `linux/arm64` and install Node and Python dependencies in the sandbox rather than copying `node_modules` or `.venv` from your Mac.
