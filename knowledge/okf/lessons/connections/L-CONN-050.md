---
type: "IDMC Lesson"
title: "A DIS auto-upgrade drops hand-placed jars: also stage them in ext/deploy_to_main"
description: "When Data_Integration_Server auto-upgrades (for example 77.0.2 to 77.0.3), jars placed by hand in the old version's directories (`<ver>/connectors/thirdparty/informatica.jdbc_v2/`) are not carried forward, and tests fai…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-050"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A DIS auto-upgrade drops hand-placed jars: also stage them in ext/deploy_to_main

When Data_Integration_Server auto-upgrades (for example 77.0.2 to 77.0.3), jars placed by hand in the old version's directories (`<ver>/connectors/thirdparty/informatica.jdbc_v2/`) are not carried forward, and tests fail with a generic 'JDBC driver is available at the correct location' error. Copy the jar into the active version's directory and also into `<agent_home>/ext/deploy_to_main/bin/rdtm-extra/jdbc_v2/` and `<agent_home>/ext/deploy_to_main/bin/rdtm/javalib/` (redeployed into the active version on restart, so it survives future upgrades), fix ownership, and restart the agent. The active DIS version appears in the tomcat log file name.

# Evidence

Connection test 200 after the copy and restart (2026-08-20)[^evidence]

[^evidence]: Field evidence
