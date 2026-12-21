---
type: "IDMC Lesson"
title: "Sweep the host family first; uniform 404 with no 405 means the route is absent"
description: "IDMC fans services onto per-product hosts (`<pod>.<domain>` with `/saas`, `idmc-api.<domain>`, `cdgc-api.<domain>`, `hdm.<domain>`, `<pod>-cai`, `<pod>-mdm`, `<pod>-ing`, `<pod>-dqprofile`, `<pod>-dqcloud-api`), so reso…"
tags: ["claude-method", "law", "404", "405"]
x-idmc-id: "L-METHOD-029"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sweep the host family first; uniform 404 with no 405 means the route is absent

IDMC fans services onto per-product hosts (`<pod>.<domain>` with `/saas`, `idmc-api.<domain>`, `cdgc-api.<domain>`, `hdm.<domain>`, `<pod>-cai`, `<pod>-mdm`, `<pod>-ing`, `<pod>-dqprofile`, `<pod>-dqcloud-api`), so resolve candidate hosts by DNS (free, no auth; a bogus suffix must not resolve) before believing any service-level 404. Then use 404 versus 405 as the stopping rule: any `405` means the route exists with the wrong verb (keep going); uniform `404` across many plausible shapes, each matching its bogus twin, means the route is absent (stop and design the click in).

# Evidence

A DNS sweep found the ingestion service live on the -ing host after it had been recorded as UI-only; six MDM deploy shapes and twelve model-authoring shapes all gave 404 with no 405[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-METHOD-097](../claude-method/L-METHOD-097.md)
