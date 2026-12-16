---
type: "IDMC Lesson"
title: "An IICS catalog scan can fail at Test Connection on a transient IDMC 500: retry before changing the source"
description: "An IICS source's scan failed at Test Connection with 'Unexpected response received, code: 500 ..."
tags: ["cdgc", "gotcha", "500", "CMN_001"]
x-idmc-id: "L-CDGC-205"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IICS catalog scan can fail at Test Connection on a transient IDMC 500: retry before changing the source

An IICS source's scan failed at Test Connection with 'Unexpected response received, code: 500 ... CMN_001 ... I/O error on GET request for "https://<pod>/cloudshell/api/v1/Products": Read timed out' in the agent's `<source>_Sync.log`. The same definition scanned COMPLETED on the next try minutes later. Read the Sync log first: a 500 from cloudshell is the service, not the IICS URL, user or password.

# Evidence

failed in 124 s, COMPLETED on the retry 15 min later with no change (2026-10-17)[^evidence]

[^evidence]: Field evidence
