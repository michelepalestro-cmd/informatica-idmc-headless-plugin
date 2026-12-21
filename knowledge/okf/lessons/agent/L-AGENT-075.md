---
type: "IDMC Lesson"
title: "DIS in ERROR with subState 303 fails every connection test"
description: "If Data_Integration_Server shows ERROR with `subState` 303 (its Tomcat listens but the control plane sees it down), every connection test on that agent fails."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-075"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-27"}]
stale_after: "2026-10-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DIS in ERROR with subState 303 fails every connection test

If Data_Integration_Server shows ERROR with `subState` 303 (its Tomcat listens but the control plane sees it down), every connection test on that agent fails. Restart the agent detached ([L-AGENT-012](../agent/L-AGENT-012.md)), confirm all engines RUNNING with DIS `subState` 0, then re-test one connection.

# Evidence

After restart 8 engines RUNNING, DIS subState 0, JDBC test 200 (2026-06-27)[^evidence]

[^evidence]: Field evidence
