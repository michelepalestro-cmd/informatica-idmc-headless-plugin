---
type: "IDMC Lesson"
title: "Target-port NOT NULL flags are baked into a cloned mapping"
description: "A mapping cloned from one target type carries `notNull` on its target ports regardless of the live target's nullability, and making the target column nullable does not help."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-165"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Target-port NOT NULL flags are baked into a cloned mapping

A mapping cloned from one target type carries `notNull` on its target ports regardless of the live target's nullability, and making the target column nullable does not help. Fix it at the source: a view that coalesces nullable text columns (keep keys and timestamps native), with the mapping source repointed to `<schema>/VIEW/<view>`.

# Evidence

a run failed "Cannot set null to non-nullable column #N"; after a view repoint it ran SUCCESS 52/52[^evidence]

[^evidence]: Field evidence
