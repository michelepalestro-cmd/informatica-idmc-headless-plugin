---
type: "IDMC Lesson"
title: "A Process Server 'validation failed' (404 on the status probe) means the engine is broken"
description: "The probe had hit a cloud host root."
tags: ["cai", "gotcha", "404"]
x-idmc-id: "L-CAI-107"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-068.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Process Server 'validation failed' (404 on the status probe) means the engine is broken

The probe had hit a cloud host root. The on-agent status endpoint returned 200 with over a hundred deployed plans. Was believed 2026-07-04; overturned by [L-CAI-068](../cai/L-CAI-068.md).

# Evidence

404 on a cloud host root (2026-07-04)[^evidence]

[^evidence]: Field evidence
