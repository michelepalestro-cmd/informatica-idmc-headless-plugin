---
type: "IDMC Lesson"
title: "Copy MIME types from a genuine export: the service connector's is spelled businesssconnector"
description: "Repository-item MIME types: `application/xml+businesssconnector` (three s) for AI_SERVICE_CONNECTOR, `application/xml+connection` for AI_CONNECTION, `application/xml+process` for PROCESS."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-021"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Copy MIME types from a genuine export: the service connector's is spelled businesssconnector

Repository-item MIME types: `application/xml+businesssconnector` (three s) for AI_SERVICE_CONNECTOR, `application/xml+connection` for AI_CONNECTION, `application/xml+process` for PROCESS. A mistyped MIME type is an easy way to break a hand-built package; copy the values from a genuine export.

# Evidence

imports SUCCESSFUL with these values (2026-09-25)[^evidence]

[^evidence]: Field evidence
