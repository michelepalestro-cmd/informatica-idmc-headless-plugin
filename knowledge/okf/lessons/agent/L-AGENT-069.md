---
type: "IDMC Lesson"
title: "Where the agent keeps its state, configuration and logs"
description: "Under `<agent_home>` (default `~/infaagent` of the install user): `apps/agentcore/` (`infaagent`, `agent_start.sh`, `consoleAgentManager.sh`, `conf/infaagent.ini`, `agentcore.log` with 'Service Status Distribution ..."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-069"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Where the agent keeps its state, configuration and logs

Under `<agent_home>` (default `~/infaagent` of the install user): `apps/agentcore/` (`infaagent`, `agent_start.sh`, `consoleAgentManager.sh`, `conf/infaagent.ini`, `agentcore.log` with 'Service Status Distribution ... Deploying: N Running: N Stop: N Restart: N' lines); `apps/<Service>/<version>/` per engine; `downloads/` (installer cache); `ext/connectors/thirdparty/` and `ext/deploy_to_main/` (hand-staged drivers); `apps/Data_Integration_Server/logs/tomcat/tomcat_<ver>.log` (connection-test errors) and `apps/Data_Integration_Server/logs/s_mtt_<taskId>_<n>.log` (one session log per task run); `apps/Database_Ingestion/logs/tasks/*_<jobId>-CDC_COMBINED-*.log`; `apps/process-engine/` (Process Server). In containers without `ss`/`netstat`, poll agentcore.log for RUNNING states.

# Evidence

Paths used on four agents (2026-06-27 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
