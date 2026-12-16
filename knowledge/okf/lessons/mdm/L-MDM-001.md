---
type: "IDMC Lesson"
title: "MDM SaaS runs in the cloud pod on <pod>-mdm, not on a Secure Agent"
description: "There is no MDM engine on a Secure Agent: MDM SaaS (Business 360, Customer 360 and the other 360 apps) is hosted in the pod on `<pod>-mdm.<domain>.informaticacloud.com`."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS runs in the cloud pod on <pod>-mdm, not on a Secure Agent

There is no MDM engine on a Secure Agent: MDM SaaS (Business 360, Customer 360 and the other 360 apps) is hosted in the pod on `<pod>-mdm.<domain>.informaticacloud.com`. Agent sizing and service selection do not affect it; an agent matters only for integration jobs that move data in or out.

# Evidence

no MDM service in the engine lists of two agents (2026-07-06)[^evidence]

[^evidence]: Field evidence
