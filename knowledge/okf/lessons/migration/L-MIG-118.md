---
type: "IDMC Lesson"
title: "Per-environment substitution of CAI assets by XSLT before packaging"
description: "Promote one source tree and rewrite environment-specific settings per target with identity-copy XSLT 2.0 (Saxon, the engine CAI itself uses): move to agent = replace `sfd:deployment/sfd:targetLocation` text or insert on…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-118"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Per-environment substitution of CAI assets by XSLT before packaging

Promote one source tree and rewrite environment-specific settings per target with identity-copy XSLT 2.0 (Saxon, the engine CAI itself uses): move to agent = replace `sfd:deployment/sfd:targetLocation` text or insert one when missing; move to cloud = drop `sfd:deployment/sfd:targetLocation`; connection to agent = replace `con:agent` text; set `sfd:deployment/@tracingLevel` and `@suspendOnFault` (add the attribute when absent); replace `sfd:rest/sfd:allowedGroups|allowedUsers` from a mapping file. Drive includes and excludes per environment from a properties file (for example: all `*.PROCESS.xml` to agent group X, except `SCH-*` schedulers). With the REST migration API, recompute the changed files' checksum lines afterwards.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
