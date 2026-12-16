---
type: "IDMC Lesson"
title: "restadmin is live on dmp-us pods too; a scheduler 401 is a role gap"
description: "On a dmp-us pod, `<pod>-cai` returned real JSON for processes and URN mappings while only the scheduler returned 401, which isolates a missing role rather than an absent plane."
tags: ["cai", "overturned", "401"]
x-idmc-id: "L-CAI-048"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# restadmin is live on dmp-us pods too; a scheduler 401 is a role gap

On a dmp-us pod, `<pod>-cai` returned real JSON for processes and URN mappings while only the scheduler returned 401, which isolates a missing role rather than an absent plane. The runtime-control plane is a platform feature on both host families. Supersedes [L-CAI-106](../cai/L-CAI-106.md).

# Evidence

200 JSON for processes and URN mappings on a dmp-us pod (2026-07-25)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-106](../cai/L-CAI-106.md)
