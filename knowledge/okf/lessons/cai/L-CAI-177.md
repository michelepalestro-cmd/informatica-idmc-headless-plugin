---
type: "IDMC Lesson"
title: "A process publishes to one Run On target: clone system-service handlers per agent group and for the Cloud Server"
description: "A process can be published to only one location (Cloud Server, one agent or one agent group), so a handler that must serve several runtimes is copied once per target and named `<Handler>-<GroupName>` or `<Handler>-Cloud…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-177"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A process publishes to one Run On target: clone system-service handlers per agent group and for the Cloud Server

A process can be published to only one location (Cloud Server, one agent or one agent group), so a handler that must serve several runtimes is copied once per target and named `<Handler>-<GroupName>` or `<Handler>-Cloud`, and each runtime's System Services setting points at its own copy. The same project reported (2021) that a custom alert-handler service worked only on Secure Agents, so the Cloud Server had to use the built-in email alert. Combined with the documented rule that fault alerts fire only for processes with Suspend on Fault, test a handler per runtime before relying on it. Refines [L-CAI-162](../cai/L-CAI-162.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
