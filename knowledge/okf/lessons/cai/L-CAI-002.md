---
type: "IDMC Lesson"
title: "Poll a publish or unpublish job and read every item: items fail inside a 200"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/publish/<id>/Status` (same headers; `/unpublish/<id>/Status` for unpublish jobs; `/publish/<id>` returns job information) gives `data.attributes.…"
tags: ["cai", "route", "405"]
x-idmc-id: "L-CAI-002"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Poll a publish or unpublish job and read every item: items fail inside a 200

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/asset/v1/publish/<id>/Status` (same headers; `/unpublish/<id>/Status` for unpublish jobs; `/publish/<id>` returns job information) gives `data.attributes.jobState` (NOT_STARTED, RUNNING, IN_PROGRESS or QUEUED while it works, then SUCCESS, WARNING or ERROR) and `itemDetail[]` with `itemState`, `itemStatusDetail` and `assetPath`. The 202 and the 200 envelopes only mean the job was accepted: an item with state NOT_FOUND turns the job into WARNING and any item ERROR makes it ERROR. Poll every 4-5 s for up to about 3 minutes and stop a sequence at the first job that is not SUCCESS or WARNING. `GET` on the `/publish` starter itself returns 405 by design.

# Evidence

Status read-backs on every publish in two orgs (2026-07-09 to 2026-09-28); job and item semantics per Invoke guide pp.31-33[^evidence]

[^evidence]: Field evidence
