---
type: "IDMC Lesson"
title: "The session cache can assume a 30-minute idle timeout"
description: "Early helpers treated the IDMC session as expiring after 30 minutes of inactivity."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-099"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
status: "deprecated"
superseded_by: "/lessons/claude-method/L-METHOD-003.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The session cache can assume a 30-minute idle timeout

Early helpers treated the IDMC session as expiring after 30 minutes of inactivity. The v2 session dies about 30 minutes after it is granted, whatever the activity, so a cache must refresh by age (at most 25 minutes). Was believed 2026-06 to 2026-07; overturned by [L-METHOD-003](../claude-method/L-METHOD-003.md).

# Evidence

July helper design[^evidence]

[^evidence]: Field evidence
