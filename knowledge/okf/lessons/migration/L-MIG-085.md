---
type: "IDMC Lesson"
title: "Change a folder's description: PATCH /frs/v1/Folders('<folderId>')"
description: "PATCH https://<pod>.<domain>.informaticacloud.com/frs/v1/Folders('<folderId>') with header IDS-SESSION-ID and body {\"description\": \"...\"} answers 204, and GET /frs/v1/Folders('<folderId>') reads the new text back."
tags: ["migration", "route", "404"]
x-idmc-id: "L-MIG-085"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Change a folder's description: PATCH /frs/v1/Folders('<folderId>')

PATCH https://<pod>.<domain>.informaticacloud.com/frs/v1/Folders('<folderId>') with header IDS-SESSION-ID and body {"description": "..."} answers 204, and GET /frs/v1/Folders('<folderId>') reads the new text back. The v3 form PATCH /saas/public/core/v3/projects/<projectId>/folders/<folderId> answers 404 'No static resource'. Keep folder descriptions as a short map of the live assets they hold and where retired ones went.

# Evidence

8 folder descriptions updated and read back; the v3 route 404 (2026-11-02)[^evidence]

[^evidence]: Field evidence
