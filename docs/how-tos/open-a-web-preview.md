---
title: Open a web preview
parent: How-to guides
nav_order: 7
---

# Open a web preview

Open a development server from a [running sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi) in your host browser.

1. In the sandbox, start the server on `0.0.0.0`. For example, run `npm run dev -- --host 0.0.0.0` for a Vite project.
2. On the host, run the command below. Replace `<my-change>`, including the angle brackets, with your sandbox name. If the server uses a port other than `5173`, replace the second `5173` with the sandbox port.

   ```bash
   sbx port publish <my-change> 127.0.0.1:5173:5173
   ```

Open <http://127.0.0.1:5173> on the host. If the page does not load, check that the server is still running and that its listening address and port match steps 1 and 2. For other port mappings and bind addresses, see Docker’s [`sbx port publish` reference](https://docs.docker.com/reference/cli/sbx/port/publish/).
