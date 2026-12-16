---
type: "IDMC Lesson"
title: "The DBMI command-line client ships with the agent"
description: "Run `<agent_home>/apps/dbmicli/dbmicli.jar` with the agent's bundled JDK (`JAVA_HOME=<agent_home>/jdk`) and log in at the domain host (`<domain>.informaticacloud.com`), not the pod host."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-040"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The DBMI command-line client ships with the agent

Run `<agent_home>/apps/dbmicli/dbmicli.jar` with the agent's bundled JDK (`JAVA_HOME=<agent_home>/jdk`) and log in at the domain host (`<domain>.informaticacloud.com`), not the pod host. Task definitions are YAML (source connection and schema, table list, target connection and schema).

# Evidence

dbmicli login OK (2026-07-06)[^evidence]

[^evidence]: Field evidence
