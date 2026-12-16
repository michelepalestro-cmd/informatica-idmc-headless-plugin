---
type: "IDMC Lesson"
title: "GET /api/v2/org returns the v2 id, orgUUID, parent and sub-orgs, but no job limit"
description: "`GET <serverUrl>/api/v2/org` with header `icSessionId` returns the v2 org id, name, `orgUUID`, parent, `subOrgs` and `subOrgLimit`, plus fields such as `maxLogRows` and `restApiSessionLimit`; it does not expose the mont…"
tags: ["auth", "route", "403", "404", "REPO_10404"]
x-idmc-id: "L-AUTH-049"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET /api/v2/org returns the v2 id, orgUUID, parent and sub-orgs, but no job limit

`GET <serverUrl>/api/v2/org` with header `icSessionId` returns the v2 org id, name, `orgUUID`, parent, `subOrgs` and `subOrgLimit`, plus fields such as `maxLogRows` and `restApiSessionLimit`; it does not expose the monthly job limit. From a sub-org user, `GET /api/v2/org/<id>` returned `403 REPO_10404`, and `GET /public/core/v3/orgs/<id>` returned 404 on another org.

# Evidence

Live reads (2026-07-26, 2026-09-23 and 2026-09-28)[^evidence]

[^evidence]: Field evidence
