---
type: "IDMC Lesson"
title: "Custom fault-alert handler: bind a process to 'System Events:Runtime Alert Service' and read $po:AlertDetails"
description: "A custom alert handler is a process whose deployment is `<deployment ...><targetLocation><group></targetLocation><event eventSource=\"System Events:Runtime Alert Service\"/></deployment>` (omit targetLocation for the Clou…"
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-176"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Custom fault-alert handler: bind a process to 'System Events:Runtime Alert Service' and read $po:AlertDetails

A custom alert handler is a process whose deployment is `<deployment ...><targetLocation><group></targetLocation><event eventSource="System Events:Runtime Alert Service"/></deployment>` (omit targetLocation for the Cloud Server) and whose input is `<parameter name="Alert Details" type="reference">` with `referenceTo` = `$po:AlertDetails` (a system process object). The payload's `<AlertDetails>` carries `processId`, `processName`, `processNamespace`, `processInitiator`, `faultName`, `faultNamespace`, `faultDetails` (escaped XML of the fault, including the faulting activity's XPath in `source`), `locationPath` and `status`. After publishing, select the process as the Alert Service's custom service under Application Integration Console > Server Configuration > <agent or Cloud Server> > System Services.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
