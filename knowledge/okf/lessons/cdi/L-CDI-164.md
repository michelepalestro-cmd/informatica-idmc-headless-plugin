---
type: "IDMC Lesson"
title: "Native PostgreSQL connector type limits (enum, json, arrays) need cast views"
description: "The native PostgreSQL connector raised \"native type system does not support the data type [<ENUM>]\" and \"could not identify an equality operator for type json\", and skipped array columns."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-164"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Native PostgreSQL connector type limits (enum, json, arrays) need cast views

The native PostgreSQL connector raised "native type system does not support the data type [<ENUM>]" and "could not identify an equality operator for type json", and skipped array columns. Cast such columns to text in a source view before landing or profiling them.

# Evidence

recorded connector errors[^evidence]

[^evidence]: Field evidence
