---
title: Open a web preview
parent: How-to guides
nav_order: 6
---

# Open a web preview

Use a [running sandbox](./change-an-existing-repository.md#2-create-the-sandbox-and-start-pi). Replace `<my-change>`, including the angle brackets, with its name.

Start the development server in the sandbox so it listens on `0.0.0.0`, for example with `npm run dev -- --host 0.0.0.0` for Vite. With the sandbox running, publish the port on the host:

```bash
sbx port publish <my-change> 127.0.0.1:5173:5173
```

Open `http://127.0.0.1:5173` in your browser. Change the port number to match your project.
