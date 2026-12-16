---
type: "IDMC Lesson"
title: "Invoke an anonymous process at /active-bpel/public/rt/<orgIdV3>/<process>"
description: "`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/<ProcessApiName>` with `Content-Type: application/json`, a JSON body that matches the input parameters and no auth header returns the…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-030"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Invoke an anonymous process at /active-bpel/public/rt/<orgIdV3>/<process>

`POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/public/rt/<orgIdV3>/<ProcessApiName>` with `Content-Type: application/json`, a JSON body that matches the input parameters and no auth header returns the outputs as JSON. The tenant segment is the 22-character v3 org id. The process must be deployed with anonymous access (`<deployment><rest><allowAnonymousAccess/></rest></deployment>`, the designer's Allow anonymous access). Smoke-test each process with one valid and one invalid payload.

# Evidence

live calls answered in 270-730 ms (2026-09-24 to 2026-09-28); hundreds of real anonymous runs in July[^evidence]

[^evidence]: Field evidence
