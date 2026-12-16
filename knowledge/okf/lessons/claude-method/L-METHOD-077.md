---
type: "IDMC Lesson"
title: "Self-hosted tracker API quirks that break fleet tooling"
description: "List endpoints dropped items non-deterministically under load (never trust one full-board snapshot: retry and union; single per-issue calls are fine); labels came back as UUIDs (resolve them through the project label ma…"
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-077"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Self-hosted tracker API quirks that break fleet tooling

List endpoints dropped items non-deterministically under load (never trust one full-board snapshot: retry and union; single per-issue calls are fine); labels came back as UUIDs (resolve them through the project label map); state PATCH was eventually consistent (re-read after sign-out and re-PATCH); project names rejected `&` and parentheses; there was no issue-relation REST endpoint (dependencies were inserted in the database). Through the tracker's ORM shell: the label through-table needs project and workspace ids; removing a label is a soft delete that still shows through the raw accessor; comments regenerate their plain-text field from the HTML on save, so put idempotency markers inside the HTML; issue create takes HTML description fields; `QuerySet.delete()` did not return the usual tuple (re-count to verify).

# Evidence

Phantom labels and duplicated comments before the fixes[^evidence]

[^evidence]: Field evidence
