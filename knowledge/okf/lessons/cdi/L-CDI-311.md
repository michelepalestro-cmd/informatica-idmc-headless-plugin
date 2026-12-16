---
type: "IDMC Lesson"
title: "Validate an expression headless: POST /api/v2/expression/validate; list custom functions with GET /api/v2/customFunc"
description: "`POST <serverUrl>/api/v2/expression/validate` with `{\"@type\":\"expressionValidation\",\"expr\":\"<expr>\",\"connectionId\":\"<v2 connId>\",\"objectName\":\"<object>\",\"isSourceType\":true}` validates an expression against a source or…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-311"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Validate an expression headless: POST /api/v2/expression/validate; list custom functions with GET /api/v2/customFunc

`POST <serverUrl>/api/v2/expression/validate` with `{"@type":"expressionValidation","expr":"<expr>","connectionId":"<v2 connId>","objectName":"<object>","isSourceType":true}` validates an expression against a source or target object's fields before you embed it in a mapping. `GET <serverUrl>/api/v2/customFunc` lists the org's reusable custom functions. Both are read-only and were in the author's live smoke-test set.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
