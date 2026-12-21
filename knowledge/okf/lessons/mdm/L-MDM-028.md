---
type: "IDMC Lesson"
title: "The business-entity search route .../entity/<be>/search is 404/405, or a 403 role gap"
description: "`/business-entity/public/api/v1/entity/<be>/search` returned GET 404 and POST 405 on one pod and 403 \"Authorization Client Error\" on another."
tags: ["mdm", "gotcha", "403", "404", "405"]
x-idmc-id: "L-MDM-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The business-entity search route .../entity/<be>/search is 404/405, or a 403 role gap

`/business-entity/public/api/v1/entity/<be>/search` returned GET 404 and POST 405 on one pod and 403 "Authorization Client Error" on another. Do not build on it; use `/search/public/api/v1/search` ([L-MDM-025](../mdm/L-MDM-025.md)) or the MCP fuzzy match.

# Evidence

live on two pods (2026-07-26)[^evidence]

[^evidence]: Field evidence
