---
type: "IDMC Lesson"
title: "Full SQL ELT to BigQuery without FIRST() or INITCAP: MAX over a fixed-width order key, and a SQL transformation for the native function"
description: "The Google BigQuery V2 connector's full-SQL-ELT function list has no FIRST()/LAST() and no INITCAP, so a mapping that uses either is refused (`OPT_63321 ..."
tags: ["cdi", "recipe", "OPT_00014", "OPT_63321"]
x-idmc-id: "L-CDI-212"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Full SQL ELT to BigQuery without FIRST() or INITCAP: MAX over a fixed-width order key, and a SQL transformation for the native function

The Google BigQuery V2 connector's full-SQL-ELT function list has no FIRST()/LAST() and no INITCAP, so a mapping that uses either is refused (`OPT_63321 ... The Following <tx> is not Supported in Full SQL ELT Mode : FIRST`, `OPT_00014 SQL ELT optimization stopped due to expression [...]`) and falls back to partial pushdown or agent mode. Replace a 'Sorter + Aggregator FIRST(x)' pick (one row per group in a multi-column order) with one Aggregator `MAX(order_key)`: build `order_key` in an Expression as fixed-width, order-preserving text of the sort columns followed by the payload, for example `IIF(status = 'active', '1', '0') || TO_CHAR(IIF(ISNULL(ts), TO_DATE('1900-01-01 00:00:00', 'YYYY-MM-DD HH24:MI:SS'), ts), 'YYYY-MM-DD HH24:MI:SS.US') || <fixed-length id> || <payload>`, and cut the payload out after the Aggregator with `SUBSTR(best, <pos>, <len>)`. The optimizer writes that TO_CHAR as `FORMAT_TIMESTAMP('%Y-%m-%d %H:%M:%E6S', ...)`, always 26 characters, and Informatica `||` as a CONCAT that returns NULL only when every operand is NULL. An all-descending order needs no inversion; give NULL sort values an explicit sentinel. Link into the Aggregator only the ports it groups by or aggregates. For a warehouse function missing from the list (INITCAP), put a passive SQL transformation on the same BigQuery connection with the entered query `SELECT INITCAP(~<field>~) AS <out>` (the connector guide documents SQL transformations for pushing scalar functions and UDFs): the optimizer inlines it into the generated `INSERT ... SELECT`, so the result has the warehouse's own semantics. Build the SQL transformation in the designer's shape (one IN port per incoming field, pass-through fields as OUT `<name>_output`). The guide also refuses full SQL ELT when one transformation feeds several (documented, not tested here), so keep one Aggregator instead of a Rank branch plus a COUNT branch.

# Evidence

A 26-transformation BigQuery-to-BigQuery mapping (5 table sources, 4 Aggregators, 4 master-outer Joiners, the SQL transformation, 1 target) ran 6 of 6 times with OPT_63367 and one INSERT INTO ... SELECT; rows and checksum equal to an independent SQL answer key (496 rows) on every run; the FIRST/INITCAP version had been refused with OPT_63321 / OPT_00014 (2026-10-04)[^evidence]

[^evidence]: Field evidence
