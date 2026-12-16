---
type: "IDMC Lesson"
title: "A Hosted Agent outage shows as APP_105060 'No running service ... AgentGroup <hosted runtime id>' on every hosted connection, and hosted jobs fail within seconds with 'no active Secure Agent in group Informatica Cloud Hosted Agent'"
description: "When the Informatica Cloud Hosted Agent has no running service for an org, every connection bound to the hosted runtime fails `GET /api/v2/connection/test/<connId>` (L-CONN-014) with 403 APP_105060 naming the hosted run…"
tags: ["agent", "error", "403", "APP_105060"]
x-idmc-id: "L-AGENT-117"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Hosted Agent outage shows as APP_105060 'No running service ... AgentGroup <hosted runtime id>' on every hosted connection, and hosted jobs fail within seconds with 'no active Secure Agent in group Informatica Cloud Hosted Agent'

When the Informatica Cloud Hosted Agent has no running service for an org, every connection bound to the hosted runtime fails `GET /api/v2/connection/test/<connId>` ([L-CONN-014](../connections/L-CONN-014.md)) with 403 APP_105060 naming the hosted runtime's agent group ('No running service ... AgentGroup <hosted runtime id>'), whatever the connector (warehouse, CRM, lakehouse). Mapping tasks bound to the hosted runtime end FAILED 2-3 s after they start, with 0 rows, and the activity-log errorMsg reads 'no active Secure Agent in group Informatica Cloud Hosted Agent'. The signature that tells it apart from a connection fault ([L-CONN-018](../connections/L-CONN-018.md)): ALL hosted connections fail at once with the same agent group, while connections on your Secure Agents still pass. There is nothing to restart on your side, and the outage lasted more than 14 hours with no status notice. Open a support case early, then fail over (see the Hosted Agent outage runbook) instead of waiting.

# Evidence

5 of 5 connections bound to the hosted runtime failed their test with APP_105060 naming the hosted agent group; hosted runs failed in 2-3 s with 0 rows (11 failures in about 7 h with the 'no active Secure Agent' message); Secure Agent connections kept passing (2026-11-03)[^evidence]

[^evidence]: Field evidence
