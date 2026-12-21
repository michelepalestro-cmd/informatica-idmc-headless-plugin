---
type: "IDMC Lesson"
title: "MDM SaaS pod health check: GET https://<pod>-mdm.<domain>.informaticacloud.com/healthz"
description: "A field 'useful commands' page checks the MDM service of a pod with `GET https://<pod>-mdm.<domain>.informaticacloud.com/healthz` (its example is on a `dmp-us` domain)."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-112"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS pod health check: GET https://<pod>-mdm.<domain>.informaticacloud.com/healthz

A field 'useful commands' page checks the MDM service of a pod with `GET https://<pod>-mdm.<domain>.informaticacloud.com/healthz` (its example is on a `dmp-us` domain). Use it as a reachability test from an agent host or network before blaming MDM API calls, with normal certificate verification. The page does not show the response body or whether it needs a session, so record both on first use.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
