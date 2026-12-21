---
type: "IDMC Lesson"
title: "Fields declared JSON fail in BigQuery Simple mode; declare them STRING"
description: "A mapping that declares JSON-typed fields on a BigQuery Simple-mode connection fails, on both source tables and target columns."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-039"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fields declared JSON fail in BigQuery Simple mode; declare them STRING

A mapping that declares JSON-typed fields on a BigQuery Simple-mode connection fails, on both source tables and target columns. Declare those fields STRING in the mapping. A pre-created JSON target column still receives the text through Bulk loads. Keep the connection in Simple mode (Hybrid breaks mappings; [L-CDI-156](../cdi/L-CDI-156.md)).

# Evidence

"The mapping failed because the table contains [JSON] data type that is incompatible with the [Simple] connection mode" (2026-09-29); "JSON incompatible with Simple connection mode" (2026-07-09); runs succeeded with STRING declarations[^evidence]

[^evidence]: Field evidence
