---
type: "IDMC Lesson"
title: "A JDBC driver for the process engine without a restart: unzip the jar into apps/process-engine/ext"
description: "The process engine's Tomcat `shared.loader` (in `conf/catalina.properties` of the process-engine version folder) lists `\"${catalina.base}/../ext/\"` as a directory and `\"${catalina.base}/../ext/*.jar\"` as a glob."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-141"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A JDBC driver for the process engine without a restart: unzip the jar into apps/process-engine/ext

The process engine's Tomcat `shared.loader` (in `conf/catalina.properties` of the process-engine version folder) lists `"${catalina.base}/../ext/"` as a directory and `"${catalina.base}/../ext/*.jar"` as a glob. Tomcat expands the glob once at start, so a jar copied in later is ignored until the engine restarts, while a directory entry is searched when a class is first requested. Unzipping the driver jar (without its MANIFEST.MF) into `<agent_home>/apps/process-engine/ext` therefore puts its classes on the engine's class path without a restart. Use a driver built for the engine's JVM: the process engine runs on the agent's Java 8, so ojdbc8 (the agent's Data Gateway service package ships one), not ojdbc11 or ojdbc17. Narrows [L-CAI-065](../cai/L-CAI-065.md). Not yet exercised by a JDBC call: the connector that would use it could not be published ([L-CAI-139](../cai/L-CAI-139.md)).

# Evidence

shared.loader read on an agent; 2,702 driver files unzipped into ext on a running agent, no restart (2026-10-08) [not exercised][^evidence]

[^evidence]: Field evidence
