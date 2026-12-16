---
type: "IDMC Lesson"
title: "The Measurement Guide defines the metered unit; the rate card gives the multiplier"
description: "For Data Integration jobs (mapping task, mapping, synchronization, data transfer) one compute hour is one job running one hour on the integration service using up to four CPU cores; jobs are measured to the second with…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-004"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-11"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-11"}]
stale_after: "2027-01-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Measurement Guide defines the metered unit; the rate card gives the multiplier

For Data Integration jobs (mapping task, mapping, synchronization, data transfer) one compute hour is one job running one hour on the integration service using up to four CPU cores; jobs are measured to the second with no minimum, and more than four cores pro-rates (for example 45 minutes on 6 cores = 1.125 compute hours). Serverless compute hours are the serverless compute-unit factor times elapsed time. A CAI 'API call' is one execution of a process, subprocess, guide or OData endpoint (each subprocess call adds one), not one outbound HTTP call, and processes on a Secure Agent also accrue compute hours. The same feed therefore meters differently as a CAI process (per call) or as a CDI mapping with a REST connector (compute hours): confirm the build style before sizing.

# Evidence

Documented (Measurement Guide 39.1); guide and rate card reviewed 2026-09-11[^evidence]

[^evidence]: Field evidence
