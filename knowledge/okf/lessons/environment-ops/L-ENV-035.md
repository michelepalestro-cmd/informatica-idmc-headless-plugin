---
type: "IDMC Lesson"
title: "In server scripts use absolute paths after cd, and back files up before writing"
description: "A shell script on a server that changed directory and then wrote to a relative path truncated a live compose file."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-035"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In server scripts use absolute paths after cd, and back files up before writing

A shell script on a server that changed directory and then wrote to a relative path truncated a live compose file. Use absolute paths for every write, back the file up first, and check it afterwards.

# Evidence

The compose file was restored from its backup[^evidence]

[^evidence]: Field evidence
