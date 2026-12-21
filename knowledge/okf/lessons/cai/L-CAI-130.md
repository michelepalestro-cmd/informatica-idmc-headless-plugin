---
type: "IDMC Lesson"
title: "A process with no access configuration publishes as a private subprocess on a Secure Agent"
description: "`<deployment><rest></rest></deployment>` with no anonymous access and no allowed users, groups or roles publishes, gets no service URL, and is still callable as a subprocess from REST-started and event-started processes."
tags: ["cai", "gotcha", "401", "403"]
x-idmc-id: "L-CAI-130"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A process with no access configuration publishes as a private subprocess on a Secure Agent

`<deployment><rest></rest></deployment>` with no anonymous access and no allowed users, groups or roles publishes, gets no service URL, and is still callable as a subprocess from REST-started and event-started processes. Direct calls on the agent answer 403 on `/process-engine/public/rt/<name>` and 401 on `/process-engine/rt/<name>`. A subprocess with allowed roles is also callable as a subprocess. Use it for handlers that must not be an API. This proves [L-CAI-034](../cai/L-CAI-034.md) on a Secure Agent.

# Evidence

a parent called two children (no access, allowed roles) in 693 ms, direct calls 403 and 401 (2026-10-08); 4 production handlers subprocess-only for hours (2026-10-08)[^evidence]

[^evidence]: Field evidence
