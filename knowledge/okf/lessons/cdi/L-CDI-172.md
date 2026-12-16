---
type: "IDMC Lesson"
title: "ClickHouse through JDBC V2: truncate, string precision and UInt64 quirks"
description: "- `truncateTarget:true` can report SUCCESS and leave 0 rows."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-172"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse through JDBC V2: truncate, string precision and UInt64 quirks

- `truncateTarget:true` can report SUCCESS and leave 0 rows. Set it false and run an explicit `TRUNCATE TABLE` before each Insert-mode run. - ClickHouse `String` reports JDBC precision 0 ("Length/Precision must be > 0"). Cast outputs with `toFixedString(col,N)` in the source query; JDBC V2 strips the padding on write. - `UInt64` reads as NULL, so cast it with `toInt64`. - Use the `-shaded` driver jar, with `http_connection_provider=HTTP_URL_CONNECTION` in the URL.

# Evidence

SUCCESS with 0 rows when truncateTarget was true; clean loads after the casts[^evidence]

[^evidence]: Field evidence
