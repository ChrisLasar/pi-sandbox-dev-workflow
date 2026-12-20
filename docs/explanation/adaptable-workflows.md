---
title: Why keep the workflow adaptable
parent: Explanation
nav_order: 1
---

# Why keep the workflow adaptable

Running agentic development workflows on your own machine keeps you independent of any single hosted platform and lets you adjust the setup to each project. Separating the workflow into four distinct roles makes individual tools replaceable without rebuilding the rest of the process.

## Provider dependence

A hosted agent platform bundles the execution environment, the agent software, and model access into one service. That provider sets the prices and usage limits for the entire bundle. When the provider raises prices or tightens limits, you have to accept the new conditions or move your workflow elsewhere.

Bundling also fixes how the workflow operates. The platform controls where commands run and which tools the agent can call. A workflow built around those constraints is difficult to relocate and difficult to reshape when a project has different requirements.

## Four workflow roles

Running the workflow on your own machine lets you choose each component separately. Every workflow in this approach divides responsibilities across four roles:

| Role | Responsibility | Current starter kit |
| --- | --- | --- |
| Agent harness | Runs the interactive agent loop, tool calls, and session history | Pi |
| Isolation mechanism | Confines file edits, command execution, and network access | Docker Sandboxes (`sbx`) |
| Model provider | Supplies the language model behind each agent turn | Configured remotely via sandbox secrets |
| Review | Checks the agent's output before accepting or publishing it | Local Git diff review before pushing |

Keeping these four boundaries clear limits the cost of change. Switching to a different model provider leaves the sandbox configuration and review process intact. Replacing the agent harness or the isolation mechanism changes only the layer responsible for that job, and different projects can combine the same four roles into different workflow shapes.

## Trade-offs of local control

Keeping control on your own machine shifts maintenance onto you. You install the host tools and maintain the sandbox configuration and secrets. The included [sandbox test script](../how-tos/test-sandbox.md) reduces that risk by validating candidate settings before you install them globally.

Local execution also uses your machine's CPU and memory for builds and tests, and local disk space for sandbox images. When you connect a remote model provider, prompt data and model requests still leave your machine through the sandbox proxy, even though commands execute locally.
