---
type: "IDMC Lesson"
title: "Publish in dependency order and stop at the first failure"
description: "Publish the AI_SERVICE_CONNECTOR first, then the AI_CONNECTION that references it, then processes without connection references, then processes that call the connection."
tags: ["cai", "law"]
x-idmc-id: "L-CAI-006"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publish in dependency order and stop at the first failure

Publish the AI_SERVICE_CONNECTOR first, then the AI_CONNECTION that references it, then processes without connection references, then processes that call the connection. One call accepts at most 199 asset paths and processes them in payload order. The field scripts published one asset per call and stopped at the first job that was not SUCCESS or WARNING, which keeps the cause of a failure obvious.

# Evidence

9/9 SUCCESS in dependency order (2026-09-28); 199 limit and payload order per Invoke guide p.30[^evidence]

[^evidence]: Field evidence
