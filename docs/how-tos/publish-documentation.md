---
title: Publish the documentation
parent: How-to guides
nav_order: 7
---

# Publish the documentation on GitHub Pages

1. In the GitHub repository, go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.
2. To publish right after enabling Pages, open the **Actions** tab, select **Publish documentation**, and run the workflow on `main`. Subsequent pushes to `main` trigger the workflow automatically.
3. When the workflow succeeds, follow the deployment link to check the published site.
