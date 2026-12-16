---
type: "IDMC Lesson"
title: "BigQuery catalog sources: view SQL the lineage parser cannot read, single-backtick names, and include filters naming missing datasets"
description: "Metadata Extraction on a BigQuery catalog source parses each view's SQL to build lineage."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-151"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery catalog sources: view SQL the lineage parser cannot read, single-backtick names, and include filters naming missing datasets

Metadata Extraction on a BigQuery catalog source parses each view's SQL to build lineage. Two failure forms: (1) the BigQuery SQL analyzer throws `UnsupportedOperationException` on some views (32 times for one view that combined a raw-string regex inside a CTE used as a scalar-subquery argument, IN-subquery flags in the select list and about 20 COUNTIF calls); that view gets no lineage and looks skipped; (2) `Parse error NoViableAlt` on a single backticked fully qualified name such as `` `<project>.<dataset>.<table>` ``, while `` `<project>`.<dataset>.<table> `` parses. Other views in the same source parsed fine. Separately, an include filter that names a dataset that does not exist logs 'Could not find matching schemas': remove the entry. For views whose lineage matters, quote the project on its own and keep complex logic parse-friendly (prove any rewrite with a parity check first). The v2 connection browse proves nothing about which tables a scan will see ([L-CONN-016](../connections/L-CONN-016.md)): Metadata Extraction does.

# Evidence

One scan log: 32 UnsupportedOperationException for one view, one NoViableAlt on a single-backtick name, 'Could not find matching schemas' for a stale include entry; 54 other views read fine; the NoViableAlt view parsed after re-quoting[^evidence]

[^evidence]: Field evidence
