---
type: "IDMC Lesson"
title: "Tag a taskflow run with a custom instance name: TF-INSTANCE-NAME header or RunAJob -in"
description: "When running a published taskflow through `<pod root>/active-bpel/rt/<apiName>`, add header `TF-INSTANCE-NAME: <customName>` (URL-encode non-ASCII); with the RunAJob utility use `runAJobCli -t TASKFLOW -un <taskflowName…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-211"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tag a taskflow run with a custom instance name: TF-INSTANCE-NAME header or RunAJob -in

When running a published taskflow through `<pod root>/active-bpel/rt/<apiName>`, add header `TF-INSTANCE-NAME: <customName>` (URL-encode non-ASCII); with the RunAJob utility use `runAJobCli -t TASKFLOW -un <taskflowName> -in <customName>`. The run then shows in My Jobs as `<taskflow name>-<custom name>-<runId>`, which lets a caller find its own run among concurrent ones. RunAJob rejects custom names with spaces, punctuation or meta characters and Japanese text.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
