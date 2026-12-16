---
type: "IDMC Lesson"
title: "Send the three identity headers on every CDGC call"
description: "CDGC routes sit behind `ccgf-auth-pep`."
tags: ["cdgc", "law", "500"]
x-idmc-id: "L-CDGC-002"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send the three identity headers on every CDGC call

CDGC routes sit behind `ccgf-auth-pep`. Send `Authorization: Bearer <jwt>`, `IDS-SESSION-ID: <sessionId>` and `X-INFA-ORG-ID: <orgIdV3>` (plus `Content-Type`/`Accept: application/json`) on every call; search also needs `X-INFA-SEARCH-LANGUAGE: elasticsearch`. Some GETs tolerate Bearer only, but runs, creates and updates do not: a missing header shows up as 401, as 500 "Login sessionID is missing" from ccgf-auth-pep (or 406) on a scan run, or as a runtime-environment validation failure on catalog-source create (Informatica KB 000221244).

# Evidence

Bearer-only run = 500; with the three headers = 201 + jobId; creates validated only with IDS-SESSION-ID[^evidence]

[^evidence]: Field evidence
