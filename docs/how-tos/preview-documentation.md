---
title: Preview the documentation
parent: Contributing and maintenance
nav_order: 1
render_with_liquid: false
---

# Build and preview this site locally

Build this Jekyll site before publishing so you can inspect the rendered pages, navigation, and links. If you have Ruby 3.3 and Bundler, [preview the site on the host](#preview-the-site-on-the-host). Otherwise use the Jekyll kit after [setting up Pi and `sbx`](./set-up-a-machine.md). See the [kit requirements](../reference/kits.md).

## 1. Enable the kit for this repository

On the host, add this to `sbxenv.yaml` at the root of this repository. If the file already exists, add the kit to its existing `kits` list. Leave the global configuration unchanged.

```yaml
schemaVersion: "1"
kits:
  - ${{ env.fileDir }}/sandbox/jekyll
```

For screenshot checks of rendered pages, add the headless browser kit to the same list:

```yaml
  - ${{ env.fileDir }}/sandbox/headless-browser
```

From the repository root, check that the plan lists the Jekyll kit and `clone: true`, then start a new sandbox. An existing sandbox will not pick up the new kit.

```bash
sbx --cloud=false env plan --name jekyll-preview
sbx --cloud=false env run --name jekyll-preview
```

The preview uses the sandbox clone, not the host checkout. Commit host edits before creating the clone if you want them in the preview, or edit the files in the sandbox.

## 2. Open the preview

The [Jekyll kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/jekyll/jekyll.yaml) checks for missing gems at startup and installs them without changing `Gemfile.lock`. It runs Jekyll in the background and watches `docs/` for changes.

The kit forwards sandbox port 4000 to a loopback port chosen by `sbx`. In a second host terminal, look up the current port:

```bash
sbx --cloud=false port ls jekyll-preview
```

Open `http://127.0.0.1:<host-port>/` in your host browser, replacing `<host-port>` with the listed host port. Save changes under `docs/` in the sandbox clone, then refresh the browser to see the rebuilt page.

### Check a rendered page

The [headless browser kit](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/sandbox/headless-browser/headless-browser.yaml) installs `chromium-headless-shell` for checks without a browser window. Add it as shown in step 1 before creating the sandbox. The preview serves each page at the root of the site, without the `docs/` directory and with an `.html` extension, for example `/how-tos/preview-documentation.html`.

To take a screenshot of a page, run this in Pi and replace the page path with the one to check:

```text
!chromium-headless-shell --no-sandbox --disable-gpu --hide-scrollbars --window-size=1280,2400 --screenshot=page.png http://127.0.0.1:4000/how-tos/preview-documentation.html
```

The command writes `page.png` to the current directory. Open the file to check the navigation order, the link targets, and the rendered tables or diagrams. Delete the screenshot afterwards.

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

Open <http://localhost:4000/>. Jekyll rebuilds when you save changes under `docs/`.

## Check the rendered pages

Open the affected pages from the sidebar. Check that each page appears under the intended section and in the right order. Follow the changed links, including links to headings, and check any diagrams or code blocks on those pages.
