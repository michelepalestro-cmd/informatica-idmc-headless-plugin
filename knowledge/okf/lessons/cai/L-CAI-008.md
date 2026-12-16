---
type: "IDMC Lesson"
title: "Delete CAI assets through FRS, and only after unpublishing them"
description: "FRS refuses to delete an asset that is still published or out of date (`FRS_082`)."
tags: ["cai", "route", "FRS_070", "FRS_082", "FRS_087", "FRS_200"]
x-idmc-id: "L-CAI-008"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete CAI assets through FRS, and only after unpublishing them

FRS refuses to delete an asset that is still published or out of date (`FRS_082`). After unpublishing, delete in bulk with `POST https://<pod>.<domain>.informaticacloud.com/frs/v1/DeleteEntities` and `{"artifactIds":["<frsGuid>", ...]}` (header `IDS-SESSION-ID`; per item `FRS_200` deleted, `FRS_082` still published, `FRS_087` project not empty) or one at a time with `DELETE .../frs/api/v1/BaseEntities('<frsGuid>')` (204). `DELETE .../frs/api/v1/Documents('<id>')` returns 403. Read each id back: `FRS_070` means not found.

# Evidence

81 of 83 legacy CAI objects removed with FRS_070 read-backs (2026-09-28); one integration's processes removed from two orgs (2026-09-29)[^evidence]

[^evidence]: Field evidence
