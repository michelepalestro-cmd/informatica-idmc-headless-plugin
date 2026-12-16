---
type: "IDMC Lesson"
title: "Decide where logic lives; SQL in a copy-data task is CDI SQL, not CDQ"
description: "Putting all logic in IDMC makes rules reusable, visible in lineage and editable by non-SQL users, at a pushdown cost."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-112"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Decide where logic lives; SQL in a copy-data task is CDI SQL, not CDQ

Putting all logic in IDMC makes rules reusable, visible in lineage and editable by non-SQL users, at a pushdown cost. Keeping logic as warehouse SQL fits a headless build. Neither is an Informatica requirement: choose deliberately and write it down. When cleanse, dedup or DQ logic is warehouse SQL inside mapping tasks, describe it as CDI SQL, not as Cloud Data Quality, and say which steps are genuine CDQ assets.

# Evidence

an architecture review corrected labels; the copy-data design ran all cleanse and DQ as warehouse SQL[^evidence]

[^evidence]: Field evidence
