---
type: "IDMC Lesson"
title: "Delete a connection with DELETE /api/v2/connection/<connId>, after a used-by check"
description: "`DELETE <serverUrl>/api/v2/connection/<connId>` returns 200 and leaves no orphan (an Amazon S3 v2 create-then-delete round trip proved it); a read-back 403 or 404 means gone."
tags: ["connections", "route", "403", "404", "REPO_10242"]
x-idmc-id: "L-CONN-017"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete a connection with DELETE /api/v2/connection/<connId>, after a used-by check

`DELETE <serverUrl>/api/v2/connection/<connId>` returns 200 and leaves no orphan (an Amazon S3 v2 create-then-delete round trip proved it); a read-back 403 or 404 means gone. Check users first: REPO_10242 means mappings still reference the connection, and 'used by another asset' means a catalog source holds it. In a cleanup, delete connections late, after the tasks, mappings and catalog sources that use them.

# Evidence

Create/delete round trip (2026-07-04/09); connection deletes in a headless org cleanup (2026-09-28)[^evidence]

[^evidence]: Field evidence
