---
type: "IDMC Lesson"
title: "Scan every host for consumers of the source org before repointing"
description: "Walk the app and tooling trees, cron tables, systemd units and env files, and classify each hit: hosts (login domain, pod, `-cai`, `-ing`, `-dqprofile`, `idmc-api`, `cdgc-api`, MCP hosts), org ids of both shapes, v2 ids…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-041"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Scan every host for consumers of the source org before repointing

Walk the app and tooling trees, cron tables, systemd units and env files, and classify each hit: hosts (login domain, pod, `-cai`, `-ing`, `-dqprofile`, `idmc-api`, `cdgc-api`, MCP hosts), org ids of both shapes, v2 ids (they start with the source org's v2 id), v3 22-character ids, credential file references, helper imports, id files and CAI URLs. The result is the switch list, including consumers nobody remembered; flip runtime consumers and list design-time builders separately.

# Evidence

the scan's plan dry runs caught 3 unmapped schedule ids before GO (2026-09-28)[^evidence]

[^evidence]: Field evidence
