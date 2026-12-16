---
type: "IDMC Lesson"
title: "Workflow scripts must be ASCII, and ${VAR} inside an agent prompt is interpolated"
description: "Files passed as a workflow `scriptPath` are read with a legacy encoding, so non-ASCII characters break them: keep them ASCII."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Workflow scripts must be ASCII, and ${VAR} inside an agent prompt is interpolated

Files passed as a workflow `scriptPath` are read with a legacy encoding, so non-ASCII characters break them: keep them ASCII. Workflow scripts are JavaScript, so a literal `${VAR}` or a stray backtick inside an agent prompt template is evaluated as interpolation (`ReferenceError: VAR is not defined`): escape it as `\${VAR}` or reword.

# Evidence

Failures on a non-ASCII script and on an unescaped template variable[^evidence]

[^evidence]: Field evidence
