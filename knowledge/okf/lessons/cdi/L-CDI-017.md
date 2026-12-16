---
type: "IDMC Lesson"
title: "No headless browse of connection objects: know the connector's object path format"
description: "v2 `/api/v2/connection/{id}/objects|source|metadata|objectbrowse|objectcategories`, `/api/v2/mttask/objectDetails|browseObjects` and `/metadata/objects` all returned 404."
tags: ["cdi", "wall", "403"]
x-idmc-id: "L-CDI-017"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No headless browse of connection objects: know the connector's object path format

v2 `/api/v2/connection/{id}/objects|source|metadata|objectbrowse|objectcategories`, `/api/v2/mttask/objectDetails|browseObjects` and `/metadata/objects` all returned 404. So did v3 `/public/core/v3/connections[/{id}/objects|objectsList|metadata]` ("No static resource"). An older reference lists `GET /api/v2/connection/source/<connId>` as a source-metadata browse (200 or 403 per connection, July 2026). Write object paths from the connector's known format instead of browsing.

# Evidence

exhaustive 404s across v2 and v3 browse shapes[^evidence]

[^evidence]: Field evidence
