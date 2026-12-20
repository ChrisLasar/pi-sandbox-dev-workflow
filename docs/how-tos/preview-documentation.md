---
title: Preview the documentation
nav_order: 5
render_with_liquid: false
---

# Build and preview this site locally

Use the optional Jekyll kit to build and preview this site in a **local** Pi sandbox without installing Ruby on your host. First [set up your machine for Pi and `sbx`](./set-up-a-machine.md).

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

## 2. Install gems and build

Leave Pi running. In a second host terminal at the repository root, open a shell in the same sandbox:

```bash
sbx --cloud=false env exec --name jekyll-preview -it bash
```

In the sandbox shell, run these commands from the repository root. Bundler installs the gems from `Gemfile.lock` into `vendor/bundle/`. Jekyll writes the generated site to `_site/`.

```bash
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll build --source docs
```

## 3. Open the preview

In the sandbox shell, start the preview server:

```bash
bundle exec jekyll serve --source docs --host 0.0.0.0 --port 4000
```

The kit forwards sandbox port 4000 to a loopback port chosen by `sbx`. In a host terminal, look up the forwarded port:

```bash
sbx --cloud=false port ls jekyll-preview
```

Open `http://127.0.0.1:<host-port>/` in your host browser, replacing `<host-port>` with the listed host port. Jekyll rebuilds when files in the sandbox’s `docs/` directory change; refresh the browser to see the result. Press Ctrl+C in the sandbox shell to stop the server. See [the cleanup steps](./change-an-existing-repository.md#6-clean-up) when you no longer need the sandbox.
