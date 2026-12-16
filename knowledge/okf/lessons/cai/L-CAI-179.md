---
type: "IDMC Lesson"
title: "System URN mappings on Secure Agents and the Cloud Server: which ones not to touch"
description: "An agent's URN mapping list holds system entries that must stay as installed: `ae:internal-reporting` = `http://localhost:8080/activevos/internalreports`, `ae:task-inbox` = `http://localhost:8080/activevos-central/avc`,…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-179"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# System URN mappings on Secure Agents and the Cloud Server: which ones not to touch

An agent's URN mapping list holds system entries that must stay as installed: `ae:internal-reporting` = `http://localhost:8080/activevos/internalreports`, `ae:task-inbox` = `http://localhost:8080/activevos-central/avc`, `java:comp/env/jdbc/ActiveVOS` and `urn:aeHostEnvironmentRuntime` = `avHostEnvironmentRuntimeAccess`. Common custom entries are `ae:base-uri` (the pod's CAI base URL), `urn:environment:name` (must equal the agent name, or e.g. 'Cloud Server PROD') and `urn:environment:orgid`; on the Cloud Server `ae:agent-response-mechanism` = `async` enables asynchronous agent communication. URN values can be stored encrypted (shown as `encrypted:<base64>`). Read or set them with `/active-bpel/restadmin/urn/` on the `<pod>-cai` host.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
