---
type: "IDMC Lesson"
title: "A pre-created JSON target column carries the full text up to 32,000 characters"
description: "When the pre-created BigQuery target column is typed JSON, IDMC writes the full text as a JSON string scalar up to 32,000 characters; longer values are cut to exactly 32,000."
tags: ["cdi", "overturned", "CMN_1081"]
x-idmc-id: "L-CDI-153"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A pre-created JSON target column carries the full text up to 32,000 characters

When the pre-created BigQuery target column is typed JSON, IDMC writes the full text as a JSON string scalar up to 32,000 characters; longer values are cut to exactly 32,000. BYTES targets fail with `CMN_1081`, and "Write truncate" keeps the JSON schema across reruns. Read the text with `JSON_VALUE()` in views, fail a cycle on values of exactly 32,000, and serve the next layer as a view, since a STRING write would cut it again.

# Evidence

byte-exact live checks 176,175/176,175 and 26,067/26,067 rows; shadow and live cycles 46/46[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-186](../cdi/L-CDI-186.md)
