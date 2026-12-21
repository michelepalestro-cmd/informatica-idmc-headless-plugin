---
type: "IDMC Lesson"
title: "Catalog DQ scores roll up column -> table -> schema, not along lineage: a BI dashboard's Data Quality tab stays empty"
description: "After rule occurrences scored on warehouse columns, the tables and schemas showed the scores, but the Tableau dashboard and data source assets downstream in the lineage had an empty Data Quality tab."
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-220"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog DQ scores roll up column -> table -> schema, not along lineage: a BI dashboard's Data Quality tab stays empty

After rule occurrences scored on warehouse columns, the tables and schemas showed the scores, but the Tableau dashboard and data source assets downstream in the lineage had an empty Data Quality tab. Scores propagate up the containment hierarchy, not along data flow. To show quality next to a report, put the score in the report's own data (a scorecard table) or point users to the upstream table's tab.

# Evidence

Two demos: column and table scores visible, dashboard DQ tab empty (2026-10-17)[^evidence]

[^evidence]: Field evidence
