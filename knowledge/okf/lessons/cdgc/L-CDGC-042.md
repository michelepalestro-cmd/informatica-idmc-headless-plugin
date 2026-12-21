---
type: "IDMC Lesson"
title: "Benign COMPLETED WITH ERRORS on PostgreSQL, and orphan RUNNING rows after a delete"
description: "A PostgreSQL scan under the LENIENT strategy reports COMPLETED WITH ERRORS (e.g."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-042"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Benign COMPLETED WITH ERRORS on PostgreSQL, and orphan RUNNING rows after a delete

A PostgreSQL scan under the LENIENT strategy reports COMPLETED WITH ERRORS (e.g. 15/24 tasks) when it skips C-language extension functions (e.g. pgcrypto: "Only supported languages SQL, PL/pgSQL"); tables, columns, profiles and DQ are still ingested. After a source is deleted, Monitor can keep showing its `*_sync` job rows as RUNNING: with no scanner process and a completed Sync log they are display orphans.

# Evidence

All tables and columns ingested despite the status; 0 scanner processes behind the RUNNING rows[^evidence]

[^evidence]: Field evidence
