---
type: "IDMC Lesson"
title: "Chunking long text into 250-character columns is the only in-IDMC way past the 255 cut"
description: "After the 255-character spikes, long text was split into 16 x 250-character columns (or landed via flat files)."
tags: ["connections", "decision"]
x-idmc-id: "L-CONN-086"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-044.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Chunking long text into 250-character columns is the only in-IDMC way past the 255 cut

After the 255-character spikes, long text was split into 16 x 250-character columns (or landed via flat files). A JSON-typed BigQuery target column superseded it the same day. Was believed 2026-09-23 to 2026-09-24; overturned by [L-CONN-044](../connections/L-CONN-044.md).

# Evidence

JSON columns kept full values (2026-09-24)[^evidence]

[^evidence]: Field evidence
