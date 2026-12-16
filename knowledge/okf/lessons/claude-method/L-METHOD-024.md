---
type: "IDMC Lesson"
title: "Bogus-twin every input you control, including error codes and 503s"
description: "Probe a nonsense sibling next to the real input: the path (`/.../bogusZZZ`), the object name (`entity/ZZFAKEENTITY`), the host (an unroutable IP) and the error-producing route (`/api/v2/agent/bogusZZZ`)."
tags: ["claude-method", "law", "403", "500", "503"]
x-idmc-id: "L-METHOD-024"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bogus-twin every input you control, including error codes and 503s

Probe a nonsense sibling next to the real input: the path (`/.../bogusZZZ`), the object name (`entity/ZZFAKEENTITY`), the host (an unroutable IP) and the error-producing route (`/api/v2/agent/bogusZZZ`). If the twin answers identically (the same zero-byte 200, 403, 500 or nginx 503), the response is an artifact and says nothing about the real input. Recorded artifacts: 403/500 router answers under `/api/v2/agent/*`; an MDM 403 that fires before the metadata lookup; nginx 503 on the `-apim` / `-apigw` hosts for every path; `error [error [null]]` from a connection test aimed at an unroutable host.

# Evidence

Four artifact classes proven with twins[^evidence]

[^evidence]: Field evidence
