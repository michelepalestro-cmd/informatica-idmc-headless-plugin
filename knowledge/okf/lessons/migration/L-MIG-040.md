---
type: "IDMC Lesson"
title: "CAI public URLs embed the pod and org id, so every caller changes at cutover"
description: "Anonymous CAI endpoints look like `https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/<process>`."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI public URLs embed the pod and org id, so every caller changes at cutover

Anonymous CAI endpoints look like `https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/<process>`. Make the base URL an environment variable in every caller (a code default pointing at the old org is a trap), switch it in a separate step with one verified call, and keep the old value as the rollback. The target org needs its `CAI_Anonymous_<orgIdV3>` user.

# Evidence

a real call through the new base URL answered in 343 ms (2026-09-28)[^evidence]

[^evidence]: Field evidence
