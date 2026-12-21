---
type: "IDMC Lesson"
title: "The BigQuery V2 writer cuts STRING ports to 255 characters; a JSON-typed target column keeps the full text"
description: "Mapping tasks writing through BigQuery V2 truncated every STRING port to 255 characters whatever the target schema (tested: a varchar(4000) source view, `allowMaxFieldLength=true`, `retainFieldMetadata=true`, a pre-crea…"
tags: ["connections", "overturned", "CMN_1081"]
x-idmc-id: "L-CONN-044"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-27"}]
stale_after: "2027-01-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery V2 writer cuts STRING ports to 255 characters; a JSON-typed target column keeps the full text

Mapping tasks writing through BigQuery V2 truncated every STRING port to 255 characters whatever the target schema (tested: a varchar(4000) source view, `allowMaxFieldLength=true`, `retainFieldMetadata=true`, a pre-created STRING(4000) column, Streaming instead of Bulk: all 255). When the pre-created target column is typed JSON, IDMC writes the full text as a JSON string scalar up to 32,000 characters (longer values are cut to exactly 32,000); BYTES targets fail with CMN_1081. Write truncate keeps the JSON schema across reruns. Read it with `JSON_VALUE()` in views, and guard: fail before landing if a source value exceeds 32,000, and flag any IDMC-written STRING column whose maximum length is exactly 255 (or JSON exactly 32,000) as probable truncation.

# Evidence

All variants cut at 255; JSON columns kept full values (2026-09-24); a newly long column moved to JSON (2026-09-27)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-086](../connections/L-CONN-086.md)
