---
type: "IDMC Lesson"
title: "Diagnose JDBC failures with a probe on the agent's own JDK and the tomcat log"
description: "To separate driver, URL and credential problems from IDMC problems, compile a tiny JDBC probe with the agent's bundled JDK (for example `<agent_home>/jdk8/bin/javac`, or `java -cp <driver.jar>`) and run it against the s…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-052"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Diagnose JDBC failures with a probe on the agent's own JDK and the tomcat log

To separate driver, URL and credential problems from IDMC problems, compile a tiny JDBC probe with the agent's bundled JDK (for example `<agent_home>/jdk8/bin/javac`, or `java -cp <driver.jar>`) and run it against the same URL on the agent host. Then read the real error in `<agent_home>/apps/Data_Integration_Server/logs/tomcat/tomcat_<ver>.log` (look for `op:testConnection` and `adpId:com.informatica.adapter.jdbc_v2`), and the database's own auth log.

# Evidence

Probe OK while the IDMC test failed; the log showed the real cause (2026-08-20)[^evidence]

[^evidence]: Field evidence
