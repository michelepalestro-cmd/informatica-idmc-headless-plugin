---
type: "IDMC Lesson"
title: "The task JSON that `task/create` accepts (PostgreSQL to BigQuery CDC)"
description: "`{\"taskType\":\"dbmi\",\"general\":{\"name\":\"<task>\",\"location\":\"<project>\",\"runtimeEnvironment\":\"<RE name>\",\"type\":\"combined\"},\"source\":{\"connection\":\"<pg conn name>\",\"schema\":\"public\",\"replicationSlotName\":\"<slot>\",\"replica…"
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-004"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The task JSON that `task/create` accepts (PostgreSQL to BigQuery CDC)

`{"taskType":"dbmi","general":{"name":"<task>","location":"<project>","runtimeEnvironment":"<RE name>","type":"combined"},"source":{"connection":"<pg conn name>","schema":"public","replicationSlotName":"<slot>","replicationPlugin":"pgoutput","publication":"<pub>","restartPointForIncrementalLoad":"LATEST","selectionRules":[{"include":"<table>"}],"customProperties":{"loadType":"CDC_COMBINED","selectionMode":"RULE_BASED","lobsEnabled":"true","pwx.cdcreader.postgresql.connection.repl.slotname":"<slot>","pwx.cdcreader.postgresql.connection.repl.publication":"<pub>","pwx.cdcreader.postgresql.connection.repl.plugin":"pgoutput"}},"target":{"connection":"<bq conn name>","schema":"<dataset>","bucket":"<gcs bucket>","directory":"<dir>","dataTypeRules":[],"customProperties":{"auditColumnsPrefix":"INFA_","targetBucket":"<gcs bucket>","targetDirectory":"<dir>"}},"runtimeOptions":{"applyCycleIntervalSecs":"10","customProperties":{"FlushPeriod":"5","rat.cdcfile.cycle.interval.secs":"10"}}}`. The slot and publication appear twice (top level and in `customProperties`); keep them equal. The quickest complete body is an existing task's: `GET /dbmi/public/api/v2/task/details?taskId=<n>` returns it as `documents[].dbmiTask`.

# Evidence

the body that created three CDC tasks on 2026-09-28/29[^evidence]

[^evidence]: Field evidence
