---
type: "IDMC Lesson"
title: "An upsert writes every mapped column; protect non-empty values at the target"
description: "An IDMC upsert writes all mapped columns, so an empty source value can blank a populated target field."
tags: ["cdi", "workaround"]
x-idmc-id: "L-CDI-167"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An upsert writes every mapped column; protect non-empty values at the target

An IDMC upsert writes all mapped columns, so an empty source value can blank a populated target field. Where the contract is "only overwrite with non-empty values", enforce it at the target with a `BEFORE UPDATE` trigger that keeps the old value when the new one is empty, or leave those columns out of the source SQL.

# Evidence

reverse-ETL moved to IDMC with the "non-empty only" contract kept[^evidence]

[^evidence]: Field evidence
