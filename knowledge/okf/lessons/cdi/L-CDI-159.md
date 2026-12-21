---
type: "IDMC Lesson"
title: "Type fidelity through generated BigQuery mappings: DATE in and out, the decimal(28,9) ceiling, and the lint rules worth enforcing"
description: "Writing a BigQuery DATE column from a synthesized mapping: the native DATE type showed as \"unknown\", and a `'YYYY-MM-DD'` string failed the Timestamp cast; send a STRING in the form `'YYYY-MM-DD 00:00:00'`."
tags: ["cdi", "gotcha", "TE_7007"]
x-idmc-id: "L-CDI-159"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Type fidelity through generated BigQuery mappings: DATE in and out, the decimal(28,9) ceiling, and the lint rules worth enforcing

Writing a BigQuery DATE column from a synthesized mapping: the native DATE type showed as "unknown", and a `'YYYY-MM-DD'` string failed the Timestamp cast; send a STRING in the form `'YYYY-MM-DD 00:00:00'`. Reading one: a DATE column declared as DATE in a source query that feeds a Salesforce date field failed with 'Unknown native type for field ... Type: DATE'; `CAST(col AS TIMESTAMP)` (midnight) loads the same date. These survived exactly: unicode text, 255+ character strings, empty string versus NULL, embedded newlines, NUMERIC with scale 9, integers above 2^53 and microsecond timestamps. A 29-digit NUMERIC overflows the platform's decimal(28,9) and fails with TE_7007: cap or cast wide numerics in the source query. Encode the known runtime traps as a lint that blocks a build: Expression OUTPUT ports that reference other OUTPUT ports; one source feeding both sides of a Joiner without sorted input; more than about 5 warehouse readers per mapping; DATE and JSON declared types; dangling or duplicate links; non-ASCII characters and '--' comments in custom SQL.

# Evidence

Consolidated-mapping build notes (2026-09-29); a type diagnostic 8/8 rows exact with one TE_7007 overflow; a DATE failure on a draft build fixed with CAST AS TIMESTAMP; the lint (106 rules) found 3 real issues in existing specs (2026-10-03)[^evidence]

[^evidence]: Field evidence
