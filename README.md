# pi-sandbox-dev-workflow

A personal workflow for developing with Pi in Docker Sandboxes (`sbx`), with reusable configuration, sandbox kits, and a smoke-test script.

Start with the [documentation](./docs/index.md) or browse the [published site](https://chrislasar.github.io/pi-sandbox-dev-workflow/). The [agent instructions](./AGENTS.md) describe how Pi and GitHub Copilot should work in this repository.

## Preview the documentation locally

Use the [Jekyll sandbox kit](./docs/how-tos/preview-documentation.md) to start a local preview automatically when the sandbox starts. Jekyll rebuilds the site when files in `docs/` change, without requiring Ruby on your host.

Alternatively, from the repository root with Ruby 3.3 and Bundler installed:

```bash
bundle install
bundle exec jekyll serve --source docs
```

Open <http://localhost:4000/>. Jekyll uses `docs/index.md` as the home page. Add new guides under `docs/how-tos/` with `title` and `nav_order` in their YAML front matter. Use relative links with the `.md` extension between documentation pages.

## Publish the documentation

In the GitHub repository, go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**. The **Publish documentation** workflow builds and publishes the site on pushes to `main`. To publish right after enabling Pages, run the workflow manually on `main` from the **Actions** tab.
