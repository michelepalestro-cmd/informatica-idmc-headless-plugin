---
type: "IDMC Lesson"
title: "BI live queries and pure warehouse SQL consume 0 IPU"
description: "A BI tool live-querying curated warehouse views (for example with a read-only service account) needs no IDMC step and consumes 0 IPU, and marts built purely by warehouse SQL outside IDMC also consume 0 IPU."
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-012"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BI live queries and pure warehouse SQL consume 0 IPU

A BI tool live-querying curated warehouse views (for example with a read-only service account) needs no IDMC step and consumes 0 IPU, and marts built purely by warehouse SQL outside IDMC also consume 0 IPU. IPU is consumed by IDMC task runs (pushdown included), CAI and the other metered services.

# Evidence

Design notes (2026-09-22 to 2026-09-24)[^evidence]

[^evidence]: Field evidence
