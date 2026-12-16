---
type: "IDMC Lesson"
title: "The helper returns (status, body) and does not raise: check the status"
description: "A `call()` that returns `(HTTP status, parsed JSON or text)` for 2xx and error answers alike lets an error payload be read as data when the caller treats the return value as the body or ignores the status."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-006"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The helper returns (status, body) and does not raise: check the status

A `call()` that returns `(HTTP status, parsed JSON or text)` for 2xx and error answers alike lets an error payload be read as data when the caller treats the return value as the body or ignores the status. Unpack the tuple and require the expected status before using the body; a small `body()` helper that raises on non-2xx removes the trap.

# Evidence

Recorded as the known trip in a shared operations helper[^evidence]

[^evidence]: Field evidence
