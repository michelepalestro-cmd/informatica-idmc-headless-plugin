---
type: "IDMC Lesson"
title: "DBMI is served on its own `<pod>-ing` host, not the pod `/saas` host"
description: "Database Ingestion (DBMI) REST lives on `https://<pod>-ing.<domain>.informaticacloud.com`: design and job control under `/dbmi/public/api/v2/*`, job status under `/dbmi/api/v1/task/<taskId>/job`."
tags: ["dbmi-cdc", "overturned", "404"]
x-idmc-id: "L-DBMI-001"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DBMI is served on its own `<pod>-ing` host, not the pod `/saas` host

Database Ingestion (DBMI) REST lives on `https://<pod>-ing.<domain>.informaticacloud.com`: design and job control under `/dbmi/public/api/v2/*`, job status under `/dbmi/api/v1/task/<taskId>/job`. A second prefix, `/mi/public/api/v2/*`, answers with typed DBMI errors and is unmapped. The same path gives a bare 404 on the pod host and a typed DBMI error on `-ing`, and `<pod>-ing` resolves in DNS while a bogus sibling does not. Take `<pod>` and `<domain>` from the login's `serverUrl` or `baseApiUrl`, and sweep the host family before believing any DBMI 404. Supersedes [L-DBMI-045](../dbmi-cdc/L-DBMI-045.md).

# Evidence

DNS plus same-path A/B test with a bogus-twin control (2026-07-26); full task lifecycle on two pods (2026-09-22 to 2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-DBMI-045](../dbmi-cdc/L-DBMI-045.md)
