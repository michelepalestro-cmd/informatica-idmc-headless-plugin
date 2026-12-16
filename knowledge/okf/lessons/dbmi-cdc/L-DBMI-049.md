---
type: "IDMC Lesson"
title: "A datatype rule (timestamptz to STRING) fixes the fractional-seconds defect"
description: "The first remedy for the fractional-seconds defect was a DBMI datatype rule landing timestamps as strings."
tags: ["dbmi-cdc", "decision"]
x-idmc-id: "L-DBMI-049"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
status: "deprecated"
superseded_by: "/lessons/dbmi-cdc/L-DBMI-023.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A datatype rule (timestamptz to STRING) fixes the fractional-seconds defect

The first remedy for the fractional-seconds defect was a DBMI datatype rule landing timestamps as strings. The rules never took effect for a BigQuery target, and a half-applied rule killed the job; the fix moved to the views. Was believed 2026-09-26 (hours); overturned by [L-DBMI-023](../dbmi-cdc/L-DBMI-023.md).

# Evidence

candidate fix recorded, then five failed spellings and an outage (2026-09-26)[^evidence]

[^evidence]: Field evidence
