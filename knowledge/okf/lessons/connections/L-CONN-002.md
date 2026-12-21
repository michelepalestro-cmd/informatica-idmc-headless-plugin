---
type: "IDMC Lesson"
title: "The create validator names one missing field per call: iterate until 200"
description: "POST what you have and read the answer: 403 APP_105054 (or a 400/422) names one missing or misnamed `connParams` attribute per response, so add it and repeat; 405 means stop (no such verb); 403 APP_10519 means the `type…"
tags: ["connections", "recipe", "403", "405", "APP_105054", "APP_10519", "UI_13427"]
x-idmc-id: "L-CONN-002"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The create validator names one missing field per call: iterate until 200

POST what you have and read the answer: 403 APP_105054 (or a 400/422) names one missing or misnamed `connParams` attribute per response, so add it and repeat; 405 means stop (no such verb); 403 APP_10519 means the `type` is wrong, go back to `TOOLKIT_CCI`. If one type string yields a different error from the rest (ODBC gave `UI_13427 Code page is not valid` while others gave APP_10519), your request reaches real validation and the others fail at the type gate, not at licensing. This loop found keys (`dbName`, `jdbcdriverclassname`, `connectionstring`) that appear in no local vendor PDF.

# Evidence

Iterative 105054 responses ending in 200 (2026-06-27, 2026-07-26)[^evidence]

[^evidence]: Field evidence
