---
type: "IDMC Lesson"
title: "The SQL ELT optimizer escapes backslashes itself: write a regex as the agent reads it ('\\s+'); a doubled backslash silently changes it"
description: "When the optimizer writes an Informatica string literal as BigQuery SQL it escapes every backslash, so the regex reaches the warehouse with the meaning it has in agent mode: `REG_REPLACE(x, '\\s+', ' ')` is generated as…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-213"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The SQL ELT optimizer escapes backslashes itself: write a regex as the agent reads it ('\s+'); a doubled backslash silently changes it

When the optimizer writes an Informatica string literal as BigQuery SQL it escapes every backslash, so the regex reaches the warehouse with the meaning it has in agent mode: `REG_REPLACE(x, '\s+', ' ')` is generated as `REGEXP_REPLACE(..., '\\s+', ' ')`, which collapses whitespace runs. Doubling the backslash, as the connector guide's backslash note suggests, is wrong on this path: `'\\s+'` was generated as `'\\\\s+'`, a literal backslash followed by `s`, so the step silently did nothing; the run still succeeded and even matched its answer key on data without repeated whitespace. Read the literal in the session log's generated SQL and test it with one SELECT in the warehouse (`SELECT REGEXP_REPLACE('a  b', '<literal>', ' ')`) before trusting a pushed-down regex.

# Evidence

Two full-SQL-ELT runs of one mapping (2026-10-04): spec '\\s+' gave a generated literal with 4 backslashes, spec '\s+' one with 2; a BigQuery SELECT on 'ann  <TAB> lee' returned the input unchanged for the first literal and 'ann lee' for the second, the same as r'\s+'[^evidence]

[^evidence]: Field evidence
