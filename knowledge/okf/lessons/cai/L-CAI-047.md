---
type: "IDMC Lesson"
title: "Every restadmin and invoke path has a Secure Agent twin under /process-engine"
description: "For processes deployed to a Secure Agent the same APIs answer on the agent host: `http(s)://<agentHost>:<port>/process-engine/restadmin/...` (processes, scheduler; tenant `$public`), invoke `/process-engine/rt/<service>…"
tags: ["cai", "route"]
x-idmc-id: "L-CAI-047"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every restadmin and invoke path has a Secure Agent twin under /process-engine

For processes deployed to a Secure Agent the same APIs answer on the agent host: `http(s)://<agentHost>:<port>/process-engine/restadmin/...` (processes, scheduler; tenant `$public`), invoke `/process-engine/rt/<service>`, anonymous `/process-engine/public/rt/<service>`, SOAP 1.2 under `/process-engine/soap/`. Local defaults are `http://localhost:7080/process-engine/` and `https://localhost:7443/process-engine/`.

# Evidence

documented: Invoke guide p.14, Monitor guide pp.62-108; the ports seen on agents (2026-07-04) [doc][^evidence]

[^evidence]: Field evidence
