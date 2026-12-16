---
type: "IDMC Lesson"
title: "The BigQuery V2 writer cuts every STRING port to 255 characters"
description: "Tasks built over parameterized templates typed strings as `string(255)`, and the BigQuery V2 writer silently cut longer values, whatever the target schema."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-152"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery V2 writer cuts every STRING port to 255 characters

Tasks built over parameterized templates typed strings as `string(255)`, and the BigQuery V2 writer silently cut longer values, whatever the target schema. Tested without success: a `varchar(4000)` source view, `allowMaxFieldLength=true`, `retainFieldMetadata=true`, a pre-created `STRING(4000)` column, and Streaming instead of Bulk. Land long text into JSON-typed columns ([L-CDI-153](../cdi/L-CDI-153.md)).

# Evidence

585-character values intact in a CSV target and cut in BigQuery; `overriddenFields` 400; every variant tested stayed at 255[^evidence]

[^evidence]: Field evidence
