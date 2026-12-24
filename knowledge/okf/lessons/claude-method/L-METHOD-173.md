---
type: "IDMC Lesson"
title: "Keep a 'how Claude built it' walkthrough true: re-verify every MCP and REST claim live before showing it"
description: "Before a walkthrough of a build is shown: (1) put the setup steps in real order (install the agent, enable its services, then check its health); (2) list every step the pipeline actually runs (read the taskflow's `tasks…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-173"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep a 'how Claude built it' walkthrough true: re-verify every MCP and REST claim live before showing it

Before a walkthrough of a build is shown: (1) put the setup steps in real order (install the agent, enable its services, then check its health); (2) list every step the pipeline actually runs (read the taskflow's `tasks[]`) and make sure each has a build step; (3) re-run every read-only MCP call it claims (agent health, runtimes, connection by name and test, object metadata, DQ asset search, mapping details, schedule details) with one script that never calls run_* or create_* tools, and save the results; (4) for each 'MCP not available' claim, check that the tool is listed and still answers Unknown tool when called with arguments that pass its schema; (5) cite run steps from saved evidence instead of re-running writes; (6) label steps that are not IDMC (for example loading demo rows straight into the CRM through its own API); (7) replace claims of state (bound, enabled, next run) with what a read-back shows. Log the result next to the demo.

# Evidence

Applied to a 28-step walkthrough: found 2 missing pipeline steps, an out-of-order setup step, stale folder names and a false 'schedule bound' claim; 8 MCP reads PASS live[^evidence]

[^evidence]: Field evidence
