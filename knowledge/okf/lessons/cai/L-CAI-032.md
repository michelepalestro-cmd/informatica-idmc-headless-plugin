---
type: "IDMC Lesson"
title: "Discover deployed processes and their contracts"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt` with a session header lists the deployed services; `.../active-bpel/rt/<orgIdV3>/<Process>/schema/input` returns a process's input contract."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-032"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Discover deployed processes and their contracts

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt` with a session header lists the deployed services; `.../active-bpel/rt/<orgIdV3>/<Process>/schema/input` returns a process's input contract. Append `?swagger` to an rt URL for its Swagger document and `?wsdl` to a SOAP URL (`/active-bpel/soap/<Process>`, anonymous `/active-bpel/public/soap/<Tenant>/<Process>`). Message events answer on `/active-bpel/public/rt/<Tenant>/<Process>/event/<MessageName>` (anonymous) or `/active-bpel/rt/<Process>/event/<MessageName>` (Basic).

# Evidence

list 200 with 54-68 deployed services (2026-07-06); swagger, SOAP and event forms documented (Invoke guide pp.12-14)[^evidence]

[^evidence]: Field evidence
