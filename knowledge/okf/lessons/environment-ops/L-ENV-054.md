---
type: "IDMC Lesson"
title: "Allowlisting the corporate proxy's /24 is a durable way to reach a VM"
description: "A plan listed SSH through a proxy /24 allowlist as the reach path to the agent VM."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-054"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
status: "deprecated"
superseded_by: "/lessons/environment-ops/L-ENV-011.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Allowlisting the corporate proxy's /24 is a durable way to reach a VM

A plan listed SSH through a proxy /24 allowlist as the reach path to the agent VM. The egress address kept rotating out of the allowlisted range mid-session, and the durable paths became the cloud run-command channel and an IAP jump host. Was believed 2026-09-14 to 2026-09-21; overturned by [L-ENV-011](../environment-ops/L-ENV-011.md).

# Evidence

Plan environment table[^evidence]

[^evidence]: Field evidence
