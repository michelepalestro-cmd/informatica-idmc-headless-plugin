---
type: "IDMC Lesson"
title: "Repoint connections after a database move without changing their ids"
description: "After moving source databases, update each connection in place with `POST /api/v2/connection/<connId>` and the full body (new host and port, secret re-supplied), so mapping tasks and catalog sources that reference the c…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-009"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-12"}]
stale_after: "2026-11-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repoint connections after a database move without changing their ids

After moving source databases, update each connection in place with `POST /api/v2/connection/<connId>` and the full body (new host and port, secret re-supplied), so mapping tasks and catalog sources that reference the connection id stay bound. Test before relying on it. Catalog scans that failed after the move recover on their next run.

# Evidence

4 of 4 connection tests SUCCESS with ids preserved (2026-07-12)[^evidence]

[^evidence]: Field evidence
