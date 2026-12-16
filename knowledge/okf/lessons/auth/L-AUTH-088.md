---
type: "IDMC Lesson"
title: "v3 routes answer 401 to a v2 session header, and wrappers can hide it as 'no objects'"
description: "`/public/core/v3/...` routes need `INFA-SESSION-ID: <v3 session>`."
tags: ["auth", "gotcha", "401"]
x-idmc-id: "L-AUTH-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 routes answer 401 to a v2 session header, and wrappers can hide it as 'no objects'

`/public/core/v3/...` routes need `INFA-SESSION-ID: <v3 session>`. Sending the v2 `icSessionId` returns 401 'API request does not contain a valid INFA-SESSION-ID'. A helper that returns an empty list for any non-dict body turns that 401 into '0 objects'. Check the status code before trusting an empty result, and cross-check one object you know exists.

# Evidence

401 reproduced; an empty inventory traced to a swallowed 401 (2026-09-30)[^evidence]

[^evidence]: Field evidence
