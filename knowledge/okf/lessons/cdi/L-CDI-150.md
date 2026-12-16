---
type: "IDMC Lesson"
title: "When CAI real time and a CDI batch write the same fields, both apply the same rule"
description: "If a real-time CAI process and a scheduled CDI task both write the same fields in a target system, the batch SQL must implement the same transformation rule."
tags: ["cdi", "law"]
x-idmc-id: "L-CDI-150"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# When CAI real time and a CDI batch write the same fields, both apply the same rule

If a real-time CAI process and a scheduled CDI task both write the same fields in a target system, the batch SQL must implement the same transformation rule. Otherwise the batch run minutes later silently undoes the real-time cleansing. When changing the rule, update both, prove the batch change with a full diff against the old SQL plus synthetic cases, and keep an undo of the previous task definition.

# Evidence

a full diff 701/701 rows with 0 changed columns, 12/12 synthetic cases, and 126/127 runs OK after the change[^evidence]

[^evidence]: Field evidence
