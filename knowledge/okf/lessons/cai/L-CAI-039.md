---
type: "IDMC Lesson"
title: "CAI endpoint URLs embed the pod and the org id: make the base URL configuration in every caller"
description: "Moving processes to another org or pod changes every caller's URL (`https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/...`)."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-039"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI endpoint URLs embed the pod and the org id: make the base URL configuration in every caller

Moving processes to another org or pod changes every caller's URL (`https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/...`). Read the base URL from an environment variable in each caller (a code default that embeds the old org is a trap), switch it at cutover with one verify call, and keep the old value as the rollback.

# Evidence

callers switched with a 10-30 s container recreate; first decision through the new org in 343 ms (2026-09-28)[^evidence]

[^evidence]: Field evidence
