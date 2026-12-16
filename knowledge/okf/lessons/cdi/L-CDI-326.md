---
type: "IDMC Lesson"
title: "Run industry data services (HL7, EDI parsers etc.) via /DSRepo/rest/api/v1/services/run/<serviceName>"
description: "`POST <serverUrl>/DSRepo/rest/api/v1/services/run/<serviceName>` (IDS-SESSION-ID) runs a pre-built industry data service (e.g."
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-326"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run industry data services (HL7, EDI parsers etc.) via /DSRepo/rest/api/v1/services/run/<serviceName>

`POST <serverUrl>/DSRepo/rest/api/v1/services/run/<serviceName>` (IDS-SESSION-ID) runs a pre-built industry data service (e.g. HL7_2_6_ADT_A01_Parser) on a Secure Agent group. Body: {agentGroupId (required), input:{type FILE|BUFFER, value}, output:{type FILE|BUFFER, value (path when FILE)}, additionalInputs:[{name,type,value}], additionalOutputs:[{name,type,value}], serviceParameters:[{name,value}]}. FILE paths are on the agent host; BUFFER returns the result inline in the response.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
