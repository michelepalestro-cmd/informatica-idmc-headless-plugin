---
type: "IDMC Lesson"
title: "A Salesforce catalog source on a legacy v2 Salesforce connection cannot scan"
description: "A Salesforce source bound to a connection of the legacy v2 Salesforce type fails with \"no permissions to access connections which are selected\"."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-031"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-142.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce catalog source on a legacy v2 Salesforce connection cannot scan

A Salesforce source bound to a connection of the legacy v2 Salesforce type fails with "no permissions to access connections which are selected". Putting the connection's federated id into `ConnectionId` was rejected too. Use a connection of the current Salesforce connector type for catalog scans, or accept the lineage gap. The same source on the same connection scanned a day later ([L-CDGC-142](../cdgc/L-CDGC-142.md)). Was believed 2026-09-29; overturned by [L-CDGC-142](../cdgc/L-CDGC-142.md).

# Evidence

Scan refused with that message; the federated-id variant refused as well[^evidence]

[^evidence]: Field evidence
