---
type: "IDMC Lesson"
title: "A mapping task carries no field array; field overrides over v2 return 400"
description: "Exported mapping tasks contain no field array: fields live in the mapping referenced by `mappingId`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-006"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping task carries no field array; field overrides over v2 return 400

Exported mapping tasks contain no field array: fields live in the mapping referenced by `mappingId`. So precision or type changes cannot be made on a template-based task. Use a source view or SQL that casts, change the mapping itself, or use a JSON-typed target column for long text.

# Evidence

inspection of exported task packages; `overriddenFields` → HTTP 400[^evidence]

[^evidence]: Field evidence
