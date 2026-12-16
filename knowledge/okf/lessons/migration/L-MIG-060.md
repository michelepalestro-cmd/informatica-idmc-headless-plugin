---
type: "IDMC Lesson"
title: "Retargeting a cloned mapping to another warehouse dialect by translating its SQL is disputed"
description: "A July record reports 22 mapping clones retargeted to another warehouse by exporting, translating the customQuery SQL (backticks to [schema].[table], IFNULL to ISNULL, SAFE_DIVIDE to *1.0/NULLIF) and re-importing; other…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-060"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Retargeting a cloned mapping to another warehouse dialect by translating its SQL is disputed

A July record reports 22 mapping clones retargeted to another warehouse by exporting, translating the customQuery SQL (backticks to [schema].[table], IFNULL to ISNULL, SAFE_DIVIDE to *1.0/NULLIF) and re-importing; other July records say the mapping-task retarget silently reverted and that dialect retarget by package edit was impossible. The proven levers are a connection-GUID swap inside the package ([L-MIG-020](../migration/L-MIG-020.md)) and an OVERWRITE re-import of the mapping ([L-MIG-030](../migration/L-MIG-030.md)).

# Evidence

conflicting July records (2026-07-04 to 2026-07-09)[^evidence]

[^evidence]: Field evidence
