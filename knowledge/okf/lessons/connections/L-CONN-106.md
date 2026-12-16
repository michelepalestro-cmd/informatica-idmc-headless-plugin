---
type: "IDMC Lesson"
title: "Snowflake writer: a full reload needs the runtime attribute 'presql'; the truncate flag and the transformation's Pre SQL are ignored"
description: "A Snowflake Data Cloud target with `writeOptions.truncate = true` (the task's target parameter then reads `truncateTarget: true`) and a TRUNCATE in the transformation's advanced property 'Pre SQL' still appended on ever…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-106"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Snowflake writer: a full reload needs the runtime attribute 'presql'; the truncate flag and the transformation's Pre SQL are ignored

A Snowflake Data Cloud target with `writeOptions.truncate = true` (the task's target parameter then reads `truncateTarget: true`) and a TRUNCATE in the transformation's advanced property 'Pre SQL' still appended on every run (14 rows, then 28, then 42). Putting `TRUNCATE TABLE <db>.<schema>.<table>` in the data adapter's runtime attributes made each run a clean reload: `oprRuntimeAttributes.attributes` = `[{"name": "presql", "value": ...}]` and `runtimeAttributes.attributes` = `[{"name": "Pre SQL", ...}]` (the same pair as postsql in [L-CONN-094](../connections/L-CONN-094.md)). In a mapping cloned from an older export the two containers can be empty and the class `com.informatica.metadata.template.ext.da.cloud.common.RuntimeAttribute` can be missing from `metadata.$$classInfo`: add the class under a new index and give each attribute a fresh `$$ID`. Count rows per run id after the second run, because an appending target looks right after the first one.

# Evidence

4 runs of one cloned mapping: appended with the truncate flag and with transformation Pre SQL; 14 rows / 1 run id with presql[^evidence]

[^evidence]: Field evidence
