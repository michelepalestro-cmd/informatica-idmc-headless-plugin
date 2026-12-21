---
type: "IDMC Lesson"
title: "Publishing is not API activation: activate and deactivate in the console"
description: "The first publish of a process activates its API."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publishing is not API activation: activate and deactivate in the console

The first publish of a process activates its API. If the API is later deactivated on the Application Integration Console APIs page, republishing does not reactivate it, and no verb activates or deactivates an API at any path found. When a published process does not answer, check the API status in Properties Detail and treat activation as a console step.

# Evidence

Invoke guide p.8; no activation verb found in probes (2026-07-25) [doc][^evidence]

[^evidence]: Field evidence
