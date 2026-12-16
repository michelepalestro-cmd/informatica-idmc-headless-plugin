---
type: "IDMC Lesson"
title: "Where Run On, tracing level, Suspend on Fault and allowed consumers live in PROCESS XML"
description: "All sit in the process's `<deployment>` element: `<deployment suspendOnFault=\"true|false\" tracingLevel=\"none|terse|normal|verbose\">`; Run On is a child `<targetLocation><agent or group name></targetLocation>` (absent me…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-181"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where Run On, tracing level, Suspend on Fault and allowed consumers live in PROCESS XML

All sit in the process's `<deployment>` element: `<deployment suspendOnFault="true|false" tracingLevel="none|terse|normal|verbose">`; Run On is a child `<targetLocation><agent or group name></targetLocation>` (absent means the Cloud Server); REST access is `<rest><allowedGroups><group>..</group></allowedGroups><allowedUsers><user>..</user></allowedUsers></rest>` (an empty `<rest/>` exists too). Tracing level couples persistence and logging: none = Brief/None, terse = Brief/Fault, normal = Brief/Execution with Service Data, verbose = Final/Execution with Data. An app connection's runtime is the text of `<agent>` in the connection XML.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
