---
type: "IDMC Lesson"
title: "In a shared org, some UI roles can be licence-locked for a demo user"
description: "A shared org's demo user could not see Monitor > All Jobs, Data Integration > My Jobs or the Application Integration Console ('insufficient permissions'), and adding Monitor or Operator roles failed with 'license status…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-039"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In a shared org, some UI roles can be licence-locked for a demo user

A shared org's demo user could not see Monitor > All Jobs, Data Integration > My Jobs or the Application Integration Console ('insufficient permissions'), and adding Monitor or Operator roles failed with 'license status is not enabled'. Work around it with Monitor > Running Jobs, the Operational Insights dashboards, or apps that read the job APIs directly.

# Evidence

addRoles error text (2026-09-24)[^evidence]

[^evidence]: Field evidence
