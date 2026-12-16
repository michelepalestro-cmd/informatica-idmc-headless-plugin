---
type: "IDMC Lesson"
title: "Restructure a warehouse by moving tables, not renaming databases, when hundreds of code files reference the names"
description: "A target layout of a few purpose-built databases (raw, cleaned, served, site build, ML, ops) kept the existing names for the six survivors and folded the rest in, because about 800 code files referenced them."
tags: ["environment-ops", "decision"]
x-idmc-id: "L-ENV-117"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Restructure a warehouse by moving tables, not renaming databases, when hundreds of code files reference the names

A target layout of a few purpose-built databases (raw, cleaned, served, site build, ML, ops) kept the existing names for the six survivors and folded the rest in, because about 800 code files referenced them. The first move turns the legacy tables the served layer still reads through views into real tables in the served database, with undo SQL, rehearsed on a scratch copy.

# Evidence

29 databases -> 6; ~800 code files used the names; first move: 17 legacy tables (7.6 GB) read by served views[^evidence]

[^evidence]: Field evidence
