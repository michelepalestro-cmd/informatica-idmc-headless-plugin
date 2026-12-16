---
type: "IDMC Lesson"
title: "Read or set the schema of Avro/Parquet/ORC/JSON objects on a v2 connection: POST .../fields?objectName= with a dataFormat body"
description: "For file connections with non-flat formats, `POST <serverUrl>/api/v2/connection/source/<connId>/fields?objectName=<file>` (or `/connection/target/<connId>/fields?objectName=`) with {\"@type\":\"dataFormat\", \"formatId\":\"Avr…"
tags: ["connections", "route"]
x-idmc-id: "L-CONN-152"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read or set the schema of Avro/Parquet/ORC/JSON objects on a v2 connection: POST .../fields?objectName= with a dataFormat body

For file connections with non-flat formats, `POST <serverUrl>/api/v2/connection/source/<connId>/fields?objectName=<file>` (or `/connection/target/<connId>/fields?objectName=`) with {"@type":"dataFormat", "formatId":"Avro|Parquet|ORC|JSON", "schema":"<optional schema text, e.g. a Parquet message definition>"} returns the field list ({name, type such as parquet_int32, pcType, precision, scale, isNullable, ...}); without schema the format is inferred from the data file. The doc's example spells the key `dformatId` while its table says `formatId`, so try the table name first. Flat files instead use `POST .../field/<objectName>` with flatFileAttrs (delimiter, textQualifier, escapeChar, headerLineNo, firstDataRow, rowDelimiter, consecutiveDelimiter, multiDelimitersAsAnd).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
