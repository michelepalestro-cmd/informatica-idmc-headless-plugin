---
type: "IDMC Lesson"
title: "Runtime environments: list and create on v2"
description: "`GET /api/v2/runtimeEnvironment` lists runtime environments and `POST /api/v2/runtimeEnvironment` creates one (an empty body returns 400, so the verb exists)."
tags: ["agent", "route", "404"]
x-idmc-id: "L-AGENT-035"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Runtime environments: list and create on v2

`GET /api/v2/runtimeEnvironment` lists runtime environments and `POST /api/v2/runtimeEnvironment` creates one (an empty body returns 400, so the verb exists). A Secure Agent creates its own runtime environment when it registers. The Informatica Cloud Hosted Agent is the only runtime environment usable without a Secure Agent. `GET /public/core/v3/runtimeEnvironments` returned 200 on one pod and 404 on another, and the singular `/public/core/v3/runtimeEnvironment` answered 415; prefer the v2 forms.

# Evidence

200/400/415 live; v3 plural 200 vs 404 A/B across pods (2026-07-25/26)[^evidence]

[^evidence]: Field evidence
