---
type: "IDMC Lesson"
title: "The ingress job definition's taskflow field is TASKFLOWS, not TASKFLOW as in the job template"
description: "In a jobDefinition saved over REST, `flowFrsRefParameters[0].name` must be `TASKFLOWS`."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-137"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The ingress job definition's taskflow field is TASKFLOWS, not TASKFLOW as in the job template

In a jobDefinition saved over REST, `flowFrsRefParameters[0].name` must be `TASKFLOWS`. With the template's `TASKFLOW` the definition saves without complaint and the job does not find the taskflow.

# Evidence

Job definition saved with both names; only TASKFLOWS ran (2026-12-23)[^evidence]

[^evidence]: Field evidence
