---
type: "IDMC Lesson"
title: "Unbounded Snowflake VARCHAR targets make the CDI writer run out of Java memory: give every target column a length"
description: "A Snowflake target table whose columns are plain `VARCHAR` (16,777,216 characters) made the CDI Snowflake writer fail with `java.lang.OutOfMemoryError: GC overhead limit exceeded`: it sized its buffer from the declared…"
tags: ["cdi", "gotcha", "436"]
x-idmc-id: "L-CDI-227"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unbounded Snowflake VARCHAR targets make the CDI writer run out of Java memory: give every target column a length

A Snowflake target table whose columns are plain `VARCHAR` (16,777,216 characters) made the CDI Snowflake writer fail with `java.lang.OutOfMemoryError: GC overhead limit exceeded`: it sized its buffer from the declared lengths (a block of about 436 MB for 21 such columns). Create target tables with `VARCHAR(n)`, or set the native precision in Target Fields > Edit Metadata; there, type the value and press Enter, because a pasted value does not commit.

# Evidence

the first run failed with that error; the same mapping with explicit lengths of 20 to 1,200 ran in 93 s[^evidence]

[^evidence]: Field evidence
