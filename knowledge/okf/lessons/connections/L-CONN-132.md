---
type: "IDMC Lesson"
title: "Moving a task off a downed runtime is not enough: a lookup reaches its connection through the connection's own runtime environment, so rebind the connections too"
description: "During a Hosted Agent outage, a mapping task already bound to a healthy Secure Agent still failed, because its lookup used a connection whose `runtimeEnvironmentId` was the hosted runtime."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-132"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Moving a task off a downed runtime is not enough: a lookup reaches its connection through the connection's own runtime environment, so rebind the connections too

During a Hosted Agent outage, a mapping task already bound to a healthy Secure Agent still failed, because its lookup used a connection whose `runtimeEnvironmentId` was the hosted runtime. Tasks on the same Secure Agent without such lookups kept succeeding. The task's runtime does not carry its lookup connections with it: the lookup resolves the connection through that connection's own runtime environment, so a failover must move the connections as well as the tasks. To rebind in place over v2: `GET /api/v2/connection/<id>` and keep a backup without the secret. Drop createTime/updateTime/createdBy/updatedBy/majorUpdateTime. Set the body's `runtimeEnvironmentId` and `connParams.agentGroupId` to the live runtime's v2 id (set `agentId` in the body and in connParams only to pin one agent, and remove it when going back to the hosted runtime). Re-supply every masked secret ([L-CONN-007](../connections/L-CONN-007.md); for a BigQuery key, cycle the formats until the test passes, [L-CONN-036](../connections/L-CONN-036.md)). Then `POST /api/v2/connection/<id>` and `GET /api/v2/connection/test/<id>`. Inventory both sides before you need them: tasks per runtime (`GET /api/v2/mttask`, [L-CDI-013](../cdi/L-CDI-013.md)) and connections per runtime (`GET /api/v2/connection`).

# Evidence

a golden-record task on the Secure Agent failed during the outage while lookup-free tasks on the same agent succeeded; after the warehouse connection was rebound to the Secure Agent and tested 200, the same task ran with 10,186 rows (2026-11-03)[^evidence]

[^evidence]: Field evidence
