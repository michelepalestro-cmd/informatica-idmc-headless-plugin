---
type: "IDMC Lesson"
title: "More CAI system-service names for hand-written PROCESS XML: jmsEnqueueService, avDeleteAnyEntityService"
description: "Step `<serviceName>` values and inputs seen in working processes: `jmsEnqueueService` (inputs `momManager` = the JMS connection's message manager, `destination` e.g."
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-205"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# More CAI system-service names for hand-written PROCESS XML: jmsEnqueueService, avDeleteAnyEntityService

Step `<serviceName>` values and inputs seen in working processes: `jmsEnqueueService` (inputs `momManager` = the JMS connection's message manager, `destination` e.g. `jms/queue/<name>`, `message`, `format` = XML) and `avDeleteAnyEntityService` (inputs `Connection Name`, `Object Type`, ...). Run On matters: both were published to an agent group. The Shell Command service, which runs any operating-system command on the agent host, is deliberately not documented here: use a scoped task instead.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
