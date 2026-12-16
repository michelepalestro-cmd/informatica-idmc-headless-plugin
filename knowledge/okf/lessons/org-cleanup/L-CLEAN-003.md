---
type: "IDMC Lesson"
title: "FRS DeleteEntities: batch delete with a result code per item"
description: "`POST https://<pod>.<domain>.informaticacloud.com/frs/v1/DeleteEntities` with header `IDS-SESSION-ID: <v2 icSessionId>` and body `{\"artifactIds\":[\"<frsGuid>\", ...]}` returns a code per item: `FRS_200` deleted, `FRS_082`…"
tags: ["org-cleanup", "route", "FRS_070", "FRS_082", "FRS_087", "FRS_200"]
x-idmc-id: "L-CLEAN-003"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# FRS DeleteEntities: batch delete with a result code per item

`POST https://<pod>.<domain>.informaticacloud.com/frs/v1/DeleteEntities` with header `IDS-SESSION-ID: <v2 icSessionId>` and body `{"artifactIds":["<frsGuid>", ...]}` returns a code per item: `FRS_200` deleted, `FRS_082` still published or out of date (unpublish first), `FRS_087` project not empty (delete its contents first); a later read gives `FRS_070` not found. With `INFA-SESSION-ID` instead, FRS answers with the login page. An older body, `{"deleteSpec":{"sourceSpecArr":[{"sourceEntityId":"<id>"}]}}` on `/frs/api/v1/DeleteEntities`, was tried once and its outcome was not recorded. Supersedes [L-CLEAN-031](../org-cleanup/L-CLEAN-031.md).

# Evidence

per-item codes and FRS_070 read-backs; 80 of 83 legacy CAI objects in one pass (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CLEAN-031](../org-cleanup/L-CLEAN-031.md)
