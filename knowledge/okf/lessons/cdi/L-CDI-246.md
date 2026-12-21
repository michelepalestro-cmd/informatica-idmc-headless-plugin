---
type: "IDMC Lesson"
title: "REG_EXTRACT returns NULL unless the pattern matches the whole value"
description: "In the CDI expression language REG_EXTRACT matches its pattern against the whole input, like a full match: a pattern for a leading code, `'^([0-9A-Z]+(-[0-9A-Z]+)+)'`, returned NULL on values that continue after the cod…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-246"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# REG_EXTRACT returns NULL unless the pattern matches the whole value

In the CDI expression language REG_EXTRACT matches its pattern against the whole input, like a full match: a pattern for a leading code, `'^([0-9A-Z]+(-[0-9A-Z]+)+)'`, returned NULL on values that continue after the code, and the same pattern ending in `.*` returned the code as group 1. Test an expression on real values before a run, and backfill rows already loaded with NULL.

# Evidence

rows landed with NULL; with `.*` appended the next run extracted the code (2026-10-13)[^evidence]

[^evidence]: Field evidence
