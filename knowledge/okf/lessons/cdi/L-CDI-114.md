---
type: "IDMC Lesson"
title: "As few mappings as possible: never one task per table per stage"
description: "Group same-shaped loads into one parameterized object: a Dynamic Mapping Task with one job per table, or one mapping with several pipelines."
tags: ["cdi", "law"]
x-idmc-id: "L-CDI-114"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# As few mappings as possible: never one task per table per stage

Group same-shaped loads into one parameterized object: a Dynamic Mapping Task with one job per table, or one mapping with several pipelines. Read each source table once and write every consumer from the same pipeline. Use a dependency map (reads, writes, dependencies per task) to pick merge groups: stages with no internal dependency merge first, and ordered chains (e.g. a parent-child SaaS chain) stay intact.

# Evidence

159 tasks on one template, each with ~20 s fixed cost; an 11-mapping build replaced 40 of them[^evidence]

[^evidence]: Field evidence
