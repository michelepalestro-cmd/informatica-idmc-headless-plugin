---
type: "IDMC Lesson"
title: "An isolated 500 CMN_001 on one package download retries itself"
description: "An isolated `500 CMN_001` on a single `appspec/dependency/package/.../urls/...` fetch during engine deployment is retried automatically (backoff up to 80 s) and does not stall the other packages."
tags: ["agent", "gotcha", "500", "CMN_001"]
x-idmc-id: "L-AGENT-027"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An isolated 500 CMN_001 on one package download retries itself

An isolated `500 CMN_001` on a single `appspec/dependency/package/.../urls/...` fetch during engine deployment is retried automatically (backoff up to 80 s) and does not stall the other packages. Do not intervene.

# Evidence

Observed 2026-07-26[^evidence]

[^evidence]: Field evidence
