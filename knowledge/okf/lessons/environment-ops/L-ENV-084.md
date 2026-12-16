---
type: "IDMC Lesson"
title: "Tableau REST for dashboards on IDMC outputs: connected-app JWT sign-in, OAuth-bound publish, createExtract and refresh quirks"
description: "Sign in headless with a Tableau connected app (Direct Trust): an HS256 JWT with header `kid=<secret-id>`, `iss=<client-id>` and claims `iss=<client-id>`, `aud='tableau'`, `sub=<user>@example.com`, `jti=<uuid>`, `exp` at…"
tags: ["environment-ops", "recipe", "409"]
x-idmc-id: "L-ENV-084"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau REST for dashboards on IDMC outputs: connected-app JWT sign-in, OAuth-bound publish, createExtract and refresh quirks

Sign in headless with a Tableau connected app (Direct Trust): an HS256 JWT with header `kid=<secret-id>`, `iss=<client-id>` and claims `iss=<client-id>`, `aud='tableau'`, `sub=<user>@example.com`, `jti=<uuid>`, `exp` at most 10 minutes ahead and `scp` listing only what the job needs (`tableau:content:read`, `tableau:workbooks:download`/`create`/`update`/`delete`, `tableau:views:download`, `tableau:extracts:create`, `tableau:tasks:run`, `tableau:jobs:read`). `POST /api/<ver>/auth/signin` with `{'credentials': {'jwt': <jwt>, 'site': {'contentUrl': '<site>'}}}` returns the site id and the `X-Tableau-Auth` token. Publishing a workbook whose warehouse connections ride a saved OAuth credential worked with ONE workbook-level `<connectionCredentials name='<user>@example.com' password='' embed='true' oAuth='true'/>` inside `<workbook>` (no per-connection blocks, which returned 403132, and no skipConnectionCheck); send a `<views>` list with hidden='true' entries or every sheet becomes a tab. Turn a published live workbook into an extract copy with `POST /api/<ver>/sites/<site-id>/workbooks/<id>/createExtract?encrypt=false` (API 3.27+), body `<tsRequest><datasources includeAll='true'/></tsRequest>`; that job cannot be polled with `GET .../jobs/<id>` (400031 'REST API does not support background job type :create_extracts'), so poll `GET .../jobs?filter=createdAt:gte:<ts>&pageSize=100` and match the id in `backgroundJobs` (Pending, InProgress, Success, Failed, Cancelled). Refresh with `POST .../workbooks/<id>/refresh`, body `<tsRequest/>`; 409 (409093) means a refresh is already queued or running; poll `GET .../jobs/<id>` until `completedAt` is set (`finishCode` '0' is success, failures carry `statusNotes`). Until createExtract finishes, a just-republished copy runs LIVE against the warehouse, so never rebuild it while the warehouse credential is broken. `GET .../views/<id>/data?maxAge=1` forces a fresh data pull and is a cheap canary that the warehouse login works ([L-ENV-067](../environment-ops/L-ENV-067.md)). The REST name filter (`filter=name:eq:`) splits on commas, so list workbooks and match the exact name client-side; `extractUpdateTime` is UTC text with a narrow no-break space (U+202F) before AM/PM.

# Evidence

Ran as a 1-minute cron lane from 2026-09-30: createExtract over every embedded datasource succeeded (37 of 37 became extracts, L-ENV-062); GET jobs/<id> answered 400031 for the create_extracts job; refreshes polled to finishCode 0; the single workbook-level OAuth credential block was accepted on overwrite publishes (2026-09-28 to 2026-10-01)[^evidence]

[^evidence]: Field evidence
