---
type: "IDMC Lesson"
title: "Keep outbound money and LLM calls from CAI behind an explicit spend gate"
description: "Split edges that call paid services into a safe half (webhook ingest, reconcile, read-only checks) and a gated half (live charges, model calls at volume)."
tags: ["cai", "security"]
x-idmc-id: "L-CAI-091"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep outbound money and LLM calls from CAI behind an explicit spend gate

Split edges that call paid services into a safe half (webhook ingest, reconcile, read-only checks) and a gated half (live charges, model calls at volume). Validate with test-mode keys only; the live outbound half needs explicit human approval and QA sign-off, and it migrates last.

# Evidence

gate design (2026-07-04)[^evidence]

[^evidence]: Field evidence
