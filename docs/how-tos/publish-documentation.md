---
title: Publish the documentation
parent: How-to guides
nav_order: 8
---

# Publish the documentation on GitHub Pages

Deploy this site from `main` with the [Publish documentation workflow](https://github.com/ChrisLasar/pi-sandbox-dev-workflow/blob/main/.github/workflows/pages.yml). [Preview the site](./preview-documentation.md) before pushing documentation changes.

1. In the GitHub repository, go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.
2. To deploy without a new push, open **Actions**, select **Publish documentation**, and run it on `main`. Pushes to `main` also trigger the workflow.
3. Open the deployment link in the successful workflow run. Check that the home page loads and that its navigation opens the documentation.
