---
type: "IDMC Lesson"
title: "Prove a mapping transformed data, and build its spec from the real producer"
description: "To show the engine applied logic rather than copying, join target to source on the business key, count rows where each cleansed column differs from the raw column, list before/after examples, and show that any DQ flag d…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-044"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove a mapping transformed data, and build its spec from the real producer

To show the engine applied logic rather than copying, join target to source on the business key, count rows where each cleansed column differs from the raw column, list before/after examples, and show that any DQ flag discriminates exactly the known-bad rows; pair it with the job's own read-back (success rows, rejected rows, "completed with [0] row transformation errors"). Before declaring a transform hard to reproduce, find the SQL that actually produces the live table (the running pipeline's code) and diff it against the staged spec, because staged copies go stale.

# Evidence

Per-column change counts plus 4 flagged malformed emails matched exactly; a feared mismatch vanished with the real producer SQL (0/0 diff)[^evidence]

[^evidence]: Field evidence
