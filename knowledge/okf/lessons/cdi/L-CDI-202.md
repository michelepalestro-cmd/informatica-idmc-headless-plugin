---
type: "IDMC Lesson"
title: "Full SQL ELT (pushdown) is switched on headless on the v2 mapping task: three fields, proved only by OPT_63367 in the session log"
description: "`GET <serverUrl>/api/v2/mttask/<taskId>` (header `icSessionId`), drop the read-only fields, set `\"sessionProperties\": {\"Pushdown Optimization\": \"Full\", \"Allow Temporary View for Pushdown\": \"Yes\"}` and the top-level `\"en…"
tags: ["cdi", "overturned", "BIGQUERYV2_10000", "OPT_63321", "OPT_63367", "OPT_63375", "TM_6721", "TM_6722"]
x-idmc-id: "L-CDI-202"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Full SQL ELT (pushdown) is switched on headless on the v2 mapping task: three fields, proved only by OPT_63367 in the session log

`GET <serverUrl>/api/v2/mttask/<taskId>` (header `icSessionId`), drop the read-only fields, set `"sessionProperties": {"Pushdown Optimization": "Full", "Allow Temporary View for Pushdown": "Yes"}` and the top-level `"enableCrossSchemaPushdown": true` (needed when sources and targets sit in different datasets of one warehouse), then `POST /api/v2/mttask/<taskId>` with the full body ([L-CDI-084](../cdi/L-CDI-084.md)) and read it back. The mapping's BigQuery targets must carry no write disposition, because BigQuery rejects one on DML jobs. `Pushdown Optimization: Full` on its own persists on read-back but the run stays in agent mode, which is why pushdown once looked walled; which added key is decisive was not isolated, so set all three. The only proof is the run's session log (`GET /api/v2/activity/activityLog/<entryId>/sessionLog`, [L-CDI-211](../cdi/L-CDI-211.md)): `TM_6721 Started [SQL ELT optimization]`, `OPT_63321 [Full SQL ELT optimization is supported between the source and the target system.]`, `OPT_63367 Full SQL ELT optimization was successfully enabled.`, `TM_6722 Finished [SQL ELT optimization]` (about 3 s), then for every target a `BIGQUERYV2_10000 ... final query ... in full SQL ELT mode: [INSERT INTO ...]` line between its pre-SQL and post-SQL lines; `OPT_63375` names the fallback mode, and 'Partial SQL ELT' means part of the mapping ran on the agent. No OPT_63367 and no INSERT lines means no pushdown, whatever the task JSON says. Mappings that also read or write another system cannot push down fully ([L-CDI-043](../cdi/L-CDI-043.md)). To find the REST name of any task setting without a UI capture, diff the v2 JSON of a task the UI switched against an identical task that was not switched. Prove it on an unscheduled scratch copy that writes parity targets, then gate on speed ([L-CDI-203](../cdi/L-CDI-203.md)); the rollback is `sessionProperties {}` and `enableCrossSchemaPushdown: false`.

# Evidence

A scratch copy configured over v2 ran 11 times (10 SUCCESS); every session log showed OPT_63367 and one BigQuery INSERT INTO per target (5 targets, each INSERT 0-1 s); a field-by-field diff against the agent-mode task showed only these three keys as functional differences; an earlier attempt with only 'Pushdown Optimization: Full' read back but logged no SQL ELT lines[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-042](../cdi/L-CDI-042.md)
