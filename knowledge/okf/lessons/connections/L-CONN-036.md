---
type: "IDMC Lesson"
title: "Find a working key format with a probe loop, and restore the last good value if none passes"
description: "Cycle the candidate encodings (stripped base64, full PEM, PEM without header, one-line PEM, PEM with literal `\\n`) through GET / modify / POST `/api/v2/connection/<connId>`."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-036"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Find a working key format with a probe loop, and restore the last good value if none passes

Cycle the candidate encodings (stripped base64, full PEM, PEM without header, one-line PEM, PEM with literal `\n`) through GET / modify / POST `/api/v2/connection/<connId>`. After each, run `GET /api/v2/connection/test/<connId>` and, for DBMI, `POST https://<pod>-ing.<domain>.informaticacloud.com/dbmi/public/api/v2/task/deploy/<taskId>` and poll the job. Keep the first format that passes every consumer; if none does, restore the last known-good value and split the connection.

# Evidence

No single format passed both CDI and DBMI on one pod, so two connections were created (2026-09-28)[^evidence]

[^evidence]: Field evidence
