---
type: "IDMC Lesson"
title: "The flat-file directory must be readable by the OS user of the agent that runs the task"
description: "A flat-file connection's directory must be readable (and, for targets, writable) by the OS user of the agent that runs the task."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-067"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The flat-file directory must be readable by the OS user of the agent that runs the task

A flat-file connection's directory must be readable (and, for targets, writable) by the OS user of the agent that runs the task. A second agent under its own user could not read the first agent's home (mode 750). Create a shared directory owned by `<agentuser>:<appgroup>` with mode 2775, copy the files there, and point the connection's directory at it (and any file shipper or mount that writes there).

# Evidence

The file lane ran 5/5 in the new org from the shared directory (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
