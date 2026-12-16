---
type: "IDMC Lesson"
title: "agent.do save now needs the property rows packed into the configFormJson field, or it fails 500 CMN_001"
description: "Since a vendor UI change the agent form POST no longer accepts ~1,000-1,550 flat parameters: it exceeds Tomcat's maxParameterCount and `POST /runtime/app/agent.do` answers HTTP 500 `CMN_001` within milliseconds while th…"
tags: ["agent", "gotcha", "500", "550", "CMN_001", "HTTP 500"]
x-idmc-id: "L-AGENT-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# agent.do save now needs the property rows packed into the configFormJson field, or it fails 500 CMN_001

Since a vendor UI change the agent form POST no longer accepts ~1,000-1,550 flat parameters: it exceeds Tomcat's maxParameterCount and `POST /runtime/app/agent.do` answers HTTP 500 `CMN_001` within milliseconds while the GET still works. Do what `pnAgent.packConfigFormParams` does: remove every `sysConfig*`, `customConfig*`, `engineConfig*`, `engineCustomConfigIdInput` and `isSensitiveConfig` field from the body and put them into the hidden `configFormJson` field as `{"<name>":["v1","v2",...]}` in the UI's key order (unchecked checkboxes and absent names omitted, LF newlines inside the JSON). Other fields (`id`, `name`, `version`, `actionMethod=update`, `csrfToken`) stay flat; forms without a `configFormJson` field are still sent flat. Refines [L-AGENT-088](../agent/L-AGENT-088.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
