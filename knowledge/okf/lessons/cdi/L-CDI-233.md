---
type: "IDMC Lesson"
title: "Snowflake source fields import at 16,777,216 characters: trim them, and know that the Advanced filter is passed verbatim"
description: "A Snowflake table or view with unbounded VARCHAR columns imports into a mapping source with precision 16,777,216 per field, the same memory risk as on targets (L-CDI-227): delete the fields the flow does not use and low…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-233"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake source fields import at 16,777,216 characters: trim them, and know that the Advanced filter is passed verbatim

A Snowflake table or view with unbounded VARCHAR columns imports into a mapping source with precision 16,777,216 per field, the same memory risk as on targets ([L-CDI-227](../cdi/L-CDI-227.md)): delete the fields the flow does not use and lower the precision of the rest in Edit Metadata. The source's Advanced filter is sent to Snowflake verbatim as the WHERE clause, and the reader selects only the fields used downstream. Preview Data ignores both the filter and the field edits, so verify with a run.

# Evidence

session log of the reader's SELECT (fields used + the filter as WHERE); preview showing unfiltered rows[^evidence]

[^evidence]: Field evidence
