---
title: Preview the documentation
parent: How-to guides
nav_order: 4
render_with_liquid: false
---

# Build and preview this site locally

Use the optional Jekyll kit to build and preview this site in a **local** Pi sandbox without installing Ruby on your host. First [set up your machine for Pi and `sbx`](./set-up-a-machine.md). The kit requires `sbx` v0.47.0 or later. If you already have Ruby on your machine, you can [preview the site on the host](#preview-the-site-on-the-host) instead.

## 1. Enable the kit for this repository

On the host, add this to `sbxenv.yaml` at the root of this repository. If the file already exists, add the kit to its existing `kits` list. Leave the global configuration unchanged.

```yaml
schemaVersion: "1"
kits:
  - ${{ env.fileDir }}/sandbox/jekyll
```

From the repository root, check that the plan lists the Jekyll kit and `clone: true`, then start a new sandbox. An existing sandbox will not pick up the new kit.

```bash
sbx --cloud=false env plan --name jekyll-preview
sbx --cloud=false env run --name jekyll-preview
```

The preview uses the sandbox clone, not the host checkout. Commit host edits before creating the clone if you want them in the preview, or edit the files in the sandbox.

## 2. Open the preview

Jekyll starts in the background each time the sandbox starts. Bundler installs missing gems into `vendor/bundle/` without changing `Gemfile.lock`, so the first start may take a little longer. Jekyll builds the site into `_site/` and watches `docs/` for changes.

The kit forwards sandbox port 4000 to a loopback port chosen by `sbx`. In a second host terminal, look up the current port:

```bash
sbx --cloud=false port ls jekyll-preview
```

Open `http://127.0.0.1:<host-port>/` in your host browser, replacing `<host-port>` with the listed host port. Save changes under `docs/` in the sandbox clone, then refresh the browser to see the rebuilt page.

## 3. Check the log or stop the preview

If the page does not load, check the preview log from a host terminal:

```bash
sbx --cloud=false exec jekyll-preview tail -n 50 /home/agent/.local/state/jekyll-preview/preview.log
```

Closing Pi does not stop the sandbox or the preview. To stop both while keeping your work, run this on the host:

```bash
sbx --cloud=false stop jekyll-preview
```

Run `sbx --cloud=false env run --name jekyll-preview` from the repository root to start them again. Look up the forwarded port again in case it changed. To remove the sandbox after saving your work, follow [the cleanup steps](./change-an-existing-repository.md#6-clean-up).

## Preview the site on the host

With Ruby 3.3 and Bundler installed, run these commands from the repository root:

```bash
bundle install
bundle exec jekyll serve --source docs
```

Open <http://localhost:4000/>. Jekyll serves `docs/index.md` as the home page and rebuilds when you save changes under `docs/`.
