---
type: "IDMC Lesson"
title: "Repoint a moved database by updating the connection in place: catalog sources stay bound"
description: "When a source database moves, update the existing connection with `POST <serverUrl>/api/v2/connection/<id>` (full body, secrets re-supplied, because GET masks them) instead of creating a new connection."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-049"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repoint a moved database by updating the connection in place: catalog sources stay bound

When a source database moves, update the existing connection with `POST <serverUrl>/api/v2/connection/<id>` (full body, secrets re-supplied, because GET masks them) instead of creating a new connection. Catalog sources and mapping tasks that reference the connection id stay bound, and scans that failed after the move recover on their next run.

# Evidence

4/4 connection tests SUCCESS with ids preserved; failed scans recovered[^evidence]

[^evidence]: Field evidence
