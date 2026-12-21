---
type: "IDMC Lesson"
title: "Do not double-drive; commit an unclaimed live change before fixing on top of it"
description: "Concurrent sessions re-authoring the same IDMC tasks or editing the same scripts corrupt each other: before live execution, check for recent edits by others (for example files modified in the last few minutes) and, if a…"
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-072"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not double-drive; commit an unclaimed live change before fixing on top of it

Concurrent sessions re-authoring the same IDMC tasks or editing the same scripts corrupt each other: before live execution, check for recent edits by others (for example files modified in the last few minutes) and, if a sibling is active, defer to it and mirror the honest state. When a file that is live in production has uncommitted changes from an unknown or absent session, first commit the live content as-is (so production has a source of record), then commit your fix on top; never overwrite another session's in-flight edit. Newer evidence: [L-METHOD-132](../claude-method/L-METHOD-132.md).

# Evidence

The live page was verified after the two-commit sequence[^evidence]

[^evidence]: Field evidence
