---
type: "IDMC Lesson"
title: "MDM SaaS runs in the cloud pod, not on the Secure Agent"
description: "No MDM engine exists on a Secure Agent: Business 360 and the 360 apps run in the pod behind `<pod>-mdm.<domain>`."
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-050"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS runs in the cloud pod, not on the Secure Agent

No MDM engine exists on a Secure Agent: Business 360 and the 360 apps run in the pod behind `<pod>-mdm.<domain>`. Agent sizing and service selection do not affect MDM.

# Evidence

No MDM service in the engine lists of two agents (2026-07-06)[^evidence]

[^evidence]: Field evidence
