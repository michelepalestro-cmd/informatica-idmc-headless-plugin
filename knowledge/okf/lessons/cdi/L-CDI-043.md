---
type: "IDMC Lesson"
title: "Full pushdown runs only when source and target share an ecosystem; the session log is the proof"
description: "One mapping runs with full pushdown (SQL ELT) when source and target are in the same ecosystem (proven BigQuery to BigQuery), and in agent mode when they cross ecosystems (to another warehouse, a database or a SaaS)."
tags: ["cdi", "law"]
x-idmc-id: "L-CDI-043"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Full pushdown runs only when source and target share an ecosystem; the session log is the proof

One mapping runs with full pushdown (SQL ELT) when source and target are in the same ecosystem (proven BigQuery to BigQuery), and in agent mode when they cross ecosystems (to another warehouse, a database or a SaaS). The generated warehouse SQL in the session log is the proof that pushdown happened ([L-CDI-202](../cdi/L-CDI-202.md)). Group targets by ecosystem when consolidating, and keep pushdown only where it measures faster: it writes a mapping's targets one after another ([L-CDI-203](../cdi/L-CDI-203.md)). Newer evidence: [L-CDI-305](../cdi/L-CDI-305.md).

# Evidence

Documented in the CDI guides; live-proven on a 5-target BigQuery-to-BigQuery mapping whose session logs showed OPT_63367 and one INSERT INTO per target (2026-10-01)[^evidence]

[^evidence]: Field evidence
