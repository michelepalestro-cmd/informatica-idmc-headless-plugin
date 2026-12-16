---
type: "IDMC Lesson"
title: "Keep one source of truth for builders, plans, id files and generated documents"
description: "When the same generator lives in two or three directories, a fix lands in one copy and the others keep the bug (a deleted template reference, a missing lane, retired behaviour); plan files baked into an image and copied…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-020"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep one source of truth for builders, plans, id files and generated documents

When the same generator lives in two or three directories, a fix lands in one copy and the others keep the bug (a deleted template reference, a missing lane, retired behaviour); plan files baked into an image and copied elsewhere drifted, and one copy still held the old org's ids after a migration. Keep one source per org and generate or symlink the rest, or at least diff the copies after every change. The same holds for generated documents and skills: edit the source, not the rendered copy, or the next build silently reverts the edit.

# Evidence

A diff of three builder copies showed divergent fixes; a hand edit to a generated skill was lost on rebuild[^evidence]

[^evidence]: Field evidence
