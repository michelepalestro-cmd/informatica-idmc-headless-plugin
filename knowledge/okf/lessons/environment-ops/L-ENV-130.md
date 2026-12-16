---
type: "IDMC Lesson"
title: "A free Oracle database for IDMC and CAI demos: Oracle Database 23ai Free in a container next to the Secure Agent"
description: "Run the `gvenzl/oracle-free:23-slim` image (Oracle Database 23ai Free) as a compose service on the agent host: bind 127.0.0.1:1521 only so just the local Secure Agent reaches it, set mem_limit about 3 GB and cpus 1.5, r…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-130"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A free Oracle database for IDMC and CAI demos: Oracle Database 23ai Free in a container next to the Secure Agent

Run the `gvenzl/oracle-free:23-slim` image (Oracle Database 23ai Free) as a compose service on the agent host: bind 127.0.0.1:1521 only so just the local Secure Agent reaches it, set mem_limit about 3 GB and cpus 1.5, rotate its json-file logs, restart unless-stopped, and create the schema in the pluggable database FREEPDB1. The edition is free to license and capped at 2 CPU threads, 2 GB of memory and 12 GB of user data, which suits demos. The same container served CDI loads, a CDGC Oracle catalog source (with SELECT_CATALOG_ROLE, see the ORA-00942 lesson) and PL/SQL APIs exposed through Oracle REST Data Services for CAI ([L-CAI-146](../cai/L-CAI-146.md)).

# Evidence

container healthy; version banner 23.x Free; 5 tables, 43k rows; whole-host memory caps 6.2 GB including Oracle (2026-10-08)[^evidence]

[^evidence]: Field evidence
