---
type: "IDMC Lesson"
title: "Reverse-ETL into PostgreSQL is a template task with an upsert target"
description: "Clone the template task."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-089"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reverse-ETL into PostgreSQL is a template task with an upsert target

Clone the template task. `$Source$` = the warehouse connection with `customQuery 'SELECT ... QUALIFY ROW_NUMBER() OVER (PARTITION BY <key> ORDER BY <built_at> DESC, <id>) = 1'`. `$Target$`: `targetConnectionId=<pgConnId>`, `targetObject = objectName = '<schema>/TABLE/<table>'`, labels `'<table>'`, pop `newObjectName`, `newObject=false`, empty `tgtObjectAttributes`/`runtimeAttrs`/`oprRuntimeAttrs`, `operationType='Upsert'`, `targetUpdateColumns=[<key>]`, `truncateTarget=false`. Write into a new schema beside the operational tables, and schedule it after the forward cycle.

# Evidence

first run SUCCESS (about 31,000 golden records); the reverse-ETL ran in every customer and full lane; the older in-app fan-out retired[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-187](../cdi/L-CDI-187.md)
