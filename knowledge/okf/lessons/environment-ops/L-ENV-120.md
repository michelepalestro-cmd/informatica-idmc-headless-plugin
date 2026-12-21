---
type: "IDMC Lesson"
title: "ClickHouse JSON output quotes 64-bit integers as strings, and FixedString NUL padding breaks text wrappers"
description: "Inventory scripts reading ClickHouse `FORMAT JSON` results failed when summing row counts because UInt64/Int64 values are emitted as quoted strings by default (output_format_json_quote_64bit_integers = 1)."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ClickHouse JSON output quotes 64-bit integers as strings, and FixedString NUL padding breaks text wrappers

Inventory scripts reading ClickHouse `FORMAT JSON` results failed when summing row counts because UInt64/Int64 values are emitted as quoted strings by default (output_format_json_quote_64bit_integers = 1). Cast in the reader, or set the setting to 0 for that query. From the same work: FixedString columns carry NUL padding that breaks grep-based wrappers, so read them through JSON output or trim them in SQL.

# Evidence

Inventory of 2,494 objects / 100,909 columns failed on the first sum until converted (2026-10-29)[^evidence]

[^evidence]: Field evidence
