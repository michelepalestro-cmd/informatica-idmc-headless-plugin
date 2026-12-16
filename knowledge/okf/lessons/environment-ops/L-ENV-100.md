---
type: "IDMC Lesson"
title: "Hosted Agent outage runbook: confirm, inventory, rebind tasks and connections with full-body backups, leave the exceptions, unblock the chain, undo when the runtime is back"
description: "1) Confirm it is the platform runtime: every hosted connection fails its test with APP_105060 on the hosted agent group, and hosted runs fail in seconds with 'no active Secure Agent in group Informatica Cloud Hosted Age…"
tags: ["environment-ops", "recipe", "APP_105060"]
x-idmc-id: "L-ENV-100"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Hosted Agent outage runbook: confirm, inventory, rebind tasks and connections with full-body backups, leave the exceptions, unblock the chain, undo when the runtime is back

1) Confirm it is the platform runtime: every hosted connection fails its test with APP_105060 on the hosted agent group, and hosted runs fail in seconds with 'no active Secure Agent in group Informatica Cloud Hosted Agent'. Open a support case. 2) Inventory: `GET /api/v2/mttask` and keep the tasks whose `runtimeEnvironmentId` is the hosted runtime. List the connections they use, lookups included. 3) Rebind each task: `GET /api/v2/mttask/<id>`, save the FULL body to an undo file, drop createTime, updateTime, createdBy, updatedBy, lastRunTime and agentId, set `runtimeEnvironmentId` to the Secure Agent's runtime, `POST /api/v2/mttask/<id>` (PUT is 405, [L-CDI-046](../cdi/L-CDI-046.md)) and read it back. 17 tasks moved in seconds; ids, schedules and taskflows were unchanged. 4) Rebind the connections too, re-supplying their secrets, or lookups keep failing: a lookup resolves its connection through that connection's own runtime. 5) Leave on the hosted runtime what the Secure Agent cannot serve, and accept those tasks as down. That covers Salesforce connections whose user is IP-restricted when the agent's egress IP is not in the org's Network Access ([L-CONN-110](../connections/L-CONN-110.md)), and connectors not enabled on the agent (enable them with the selections PUT, [L-CAI-066](../cai/L-CAI-066.md), and allow a few minutes for the adapter to deploy). It also covers work the agent is too small for (memory: [L-CDI-260](../cdi/L-CDI-260.md)). 6) Unblock the orchestration. A chain that stops at the first failure lets the one step still bound to the dead runtime starve unrelated steps behind it (here, data-quality checks queued behind a CRM sync). Put independent steps before it, or make that step's failure reported but non-fatal until the runtime is back. 7) Re-run the failed tasks (`POST /api/v2/job`) and check the downstream outputs. 8) When the hosted runtime is healthy, undo from the saved bodies, put the connections back and revert step 6. If tasks still fail after the move, read their error text: a warehouse-side quota can fail them too.

# Evidence

17 mapping tasks and 1 warehouse connection rebound in about 10 minutes, with backups; 4 CRM-sync tasks went back to the hosted runtime because the CRM org did not trust the agent's egress IP; the re-run chain succeeded and the downstream report refreshed; stop-on-first-failure was relaxed for the CRM sync only (2026-11-03)[^evidence]

[^evidence]: Field evidence
