---
type: "IDMC Lesson"
title: "Process Server limits you can raise per agent: 5 MB message size, heap, plan caches, Shell and Email services off by default"
description: "On a Secure Agent's Process Server, Application Integration Console > Server Configuration > <agent> > Server Settings holds 'Message size limit' and 'Message with attachments size limit' (default 5,242,880 bytes; one f…"
tags: ["cai", "fact", "400"]
x-idmc-id: "L-CAI-189"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process Server limits you can raise per agent: 5 MB message size, heap, plan caches, Shell and Email services off by default

On a Secure Agent's Process Server, Application Integration Console > Server Configuration > <agent> > Server Settings holds 'Message size limit' and 'Message with attachments size limit' (default 5,242,880 bytes; one field configuration raised both to 157,286,400 = 150 MB), 'Contribution Cache' and 'Deployment Plan Cache' (default 100; raised to 200). The Process Server JVM `min-heap`/`max-heap` (defaults '512M'/'1536M') are set under Administrator > Runtime Environments > <agent> > Process Server > JVM, and the Shell Service and Email service under System Services start disabled. The 5 MB cap in [L-CAI-051](../cai/L-CAI-051.md) is the Cloud Server's; agent-hosted processes can be given more. Restart Process Server after changes ([L-AGENT-128](../agent/L-AGENT-128.md)).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
