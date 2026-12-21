---
type: "IDMC Lesson"
title: "Auto-accepted connection assignments did not make job-level lineage appear in CLAIRE: verify before you promise it"
description: "After an IICS Lineage Discovery whose recommendations were all auto-accepted (L-CDGC-140) and rescans of the warehouse, CRM and database sources, CLAIRE still answered '0 upstream assets' for curated warehouse tables an…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-148"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Auto-accepted connection assignments did not make job-level lineage appear in CLAIRE: verify before you promise it

After an IICS Lineage Discovery whose recommendations were all auto-accepted ([L-CDGC-140](../cdgc/L-CDGC-140.md)) and rescans of the warehouse, CRM and database sources, CLAIRE still answered '0 upstream assets' for curated warehouse tables and a CRM object, and its downstream answers showed only view-on-table edges: no mapping tasks and no CRM objects. The tasks read through custom SQL queries (copy-data template tasks), which the scanner may not resolve into table-level lineage. Treat [L-CDGC-146](../cdgc/L-CDGC-146.md)'s rescan and assignment as necessary but not sufficient: check with a CLAIRE upstream and downstream prompt before a lineage story, and keep a static lineage feed for dashboards meanwhile.

# Evidence

Upstream and downstream prompts on four assets, 3 to 6 h after the discovery run and fresh rescans (unresolved)[^evidence]

[^evidence]: Field evidence
