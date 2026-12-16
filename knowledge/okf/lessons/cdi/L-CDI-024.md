---
type: "IDMC Lesson"
title: "Non-ASCII in a BigQuery customQuery fails the reader with \"missing CR\""
description: "Before storing SQL in a task, drop `--` comment lines and trailing comments, remove non-ASCII characters and strip the trailing `;`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-024"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Non-ASCII in a BigQuery customQuery fails the reader with "missing CR"

Before storing SQL in a task, drop `--` comment lines and trailing comments, remove non-ASCII characters and strip the trailing `;`. In practice the only non-ASCII characters were in comments.

# Evidence

the task failed with "IOException: missing CR" until an em dash in a comment was removed[^evidence]

[^evidence]: Field evidence
