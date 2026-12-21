---
type: "IDMC Lesson"
title: "What one CAI 'API call' is for metering"
description: "A CAI API call is one execution of a process, subprocess, guide or OData endpoint on the Process Server (each subprocess call adds one), not one outbound HTTP call, and CAI also accrues a separate compute-hours meter."
tags: ["cai", "law"]
x-idmc-id: "L-CAI-096"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-11"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-11"}]
stale_after: "2027-01-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What one CAI 'API call' is for metering

A CAI API call is one execution of a process, subprocess, guide or OData endpoint on the Process Server (each subprocess call adds one), not one outbound HTTP call, and CAI also accrues a separate compute-hours meter. The same feed meters differently as a CAI process (per call) or as a CDI mapping with a REST connector (compute hours), so confirm the build style before sizing.

# Evidence

Cloud Services Measurement Guide and rate card review (2026-09-11)[^evidence]

[^evidence]: Field evidence
