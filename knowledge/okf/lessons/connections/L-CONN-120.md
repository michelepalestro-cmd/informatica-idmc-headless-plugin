---
type: "IDMC Lesson"
title: "Databricks connection: put the personal access token in both dbToken and PersonalAccessToken, or the test says the token expired"
description: "On a newly created Databricks connection (hosted runtime, current adapter), setting only `PersonalAccessToken` made the test fail with HTTP 401 'access token has expired' although the token was fresh."
tags: ["connections", "gotcha", "HTTP 401"]
x-idmc-id: "L-CONN-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Databricks connection: put the personal access token in both dbToken and PersonalAccessToken, or the test says the token expired

On a newly created Databricks connection (hosted runtime, current adapter), setting only `PersonalAccessToken` made the test fail with HTTP 401 'access token has expired' although the token was fresh. Setting the same PAT in both `dbToken` and `PersonalAccessToken` made the test pass and the tasks run. When rotating the token, update both fields in one full-body POST (the read masks them, [L-CONN-105](../connections/L-CONN-105.md)).

# Evidence

401 'access token has expired' with one field, 200 with both, same token (2026-10-16)[^evidence]

[^evidence]: Field evidence
