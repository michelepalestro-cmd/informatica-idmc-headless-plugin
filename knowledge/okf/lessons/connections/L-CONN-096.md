---
type: "IDMC Lesson"
title: "v2 field browse of a Snowflake connection fails on duplicate catalog entries; declare the fields in the mapping instead"
description: "GET /api/v2/connection/source/<connId> and /target/<connId> return [] for a Snowflake Data Cloud connection, and /field/<table> answers 403 APP_13400 'Failed to validate the data object because the entry [<DATABASE>] al…"
tags: ["connections", "gotcha", "403", "APP_13400"]
x-idmc-id: "L-CONN-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-06"}]
stale_after: "2027-02-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 field browse of a Snowflake connection fails on duplicate catalog entries; declare the fields in the mapping instead

GET /api/v2/connection/source/<connId> and /target/<connId> return [] for a Snowflake Data Cloud connection, and /field/<table> answers 403 APP_13400 'Failed to validate the data object because the entry [<DATABASE>] already exists in the collection [null]' (with db and schema defaults in additionalparam), or the same for [SNOWFLAKE] without them. A '%2F'-encoded path returns a Tomcat 400. The v2 browse routes do not handle the connector's hierarchical names. A generated mapping does not need them: declare the fields (names and native types) in the spec; the writer's runtime attributes still come from /target/<connId>/metadata?objectName=<table>.

# Evidence

Probes on one Snowflake Data Cloud connection (2026-10-06)[^evidence]

[^evidence]: Field evidence
