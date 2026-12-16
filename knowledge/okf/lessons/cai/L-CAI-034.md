---
type: "IDMC Lesson"
title: "No access configuration means no service URL at all"
description: "If a process has neither Allowed Users/Groups nor Allow anonymous access, publishing generates no service URL, Swagger, OpenAPI or WSDL; the process can then run only as a subprocess, and it does not appear in API Manag…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-034"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# No access configuration means no service URL at all

If a process has neither Allowed Users/Groups nor Allow anonymous access, publishing generates no service URL, Swagger, OpenAPI or WSDL; the process can then run only as a subprocess, and it does not appear in API Manager.

# Evidence

documented: Invoke guide p.7, Design guide pp.200-203 [doc][^evidence]

[^evidence]: Field evidence
