---
type: "IDMC Lesson"
title: "'Show the tables that have no data quality scores' is flaky; 'Which <type> tables have no data quality scores?' is not"
description: "The generic wording passed 3 of 5 runs; the misses answered 'No tables without data quality scores were found' or 'I didn't find any relevant information'."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-087"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Show the tables that have no data quality scores' is flaky; 'Which <type> tables have no data quality scores?' is not

The generic wording passed 3 of 5 runs; the misses answered 'No tables without data quality scores were found' or 'I didn't find any relevant information'. 'Which `<source-type>` tables have no data quality scores?' passed 5 of 5 and lists the first 25 unscored tables of that source with the resource they come from. 'Show tables that have missing quality scores' and 'Which operational tables have no data quality rules or scores …' both missed. On a miss, open a new conversation and paste the prompt again.

# Evidence

13 runs in fresh conversations[^evidence]

[^evidence]: Field evidence
