---
type: "IDMC Lesson"
title: "Address IDMC objects by id, never by name"
description: "Task, taskflow and connection names repeat across folders, projects and orgs, so resolve every object to its id and act on the id: v2 ids for `/api/v2/*`, the 22-character `frsGuid` for v3 and FRS calls."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-009"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Address IDMC objects by id, never by name

Task, taskflow and connection names repeat across folders, projects and orgs, so resolve every object to its id and act on the id: v2 ids for `/api/v2/*`, the 22-character `frsGuid` for v3 and FRS calls. Resolve by path with `POST /public/core/v3/lookup {"objects":[{"path":"<project>/<folder>/<name>","type":"MTT"}]}` and require exactly one match; a v2 mapping task's v3 id is its `frsGuid`, which only the detail GET returns. In migrations and cleanups remap by id and block any file that would keep an unmapped id.

# Evidence

Same-named tasks existed in unrelated older folders; a migration flip tool cross-checked 138 name/id pairs with 0 mismatches[^evidence]

[^evidence]: Field evidence
