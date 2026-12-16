---
type: "IDMC Lesson"
title: "Edit an agent's System/Custom Configuration headless through the legacy agent.do form"
description: "There is no REST verb for agent engine configuration."
tags: ["agent", "recipe", "550"]
x-idmc-id: "L-AGENT-088"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Edit an agent's System/Custom Configuration headless through the legacy agent.do form

There is no REST verb for agent engine configuration. The Administrator shell iframes the legacy Struts form `GET <pod>.<domain>/runtime/app/agent.do?actionMethod=displayUpdate&iframeWorkspaceId=SecureAgentDetailsWS&id=<agentId>`; driven with UI session cookies, it returns one `AgentForm` (~1,550 fields: parallel `engineConfigKey`/`Value`/`Default`/`Overriden` arrays plus `customConfig*` rows) and a `csrfToken`. Change a value (set `engineConfigOverriden=true`) or add a Custom Configuration row (`customConfigEngine=Data_Integration_Server<major.minor>`, `customConfigTypeEngine=TOMCAT_CFG` or `PMRDTM_CFG`, `customConfigSubType=-1`, `customConfigName`, `customConfigValue`; for example `maxDTMProcesses`, [L-AGENT-099](../agent/L-AGENT-099.md)). Then POST the whole form as `application/x-www-form-urlencoded` with `actionMethod=update` and the `csrfToken`, and read back by re-GETting `displayUpdate`. The cloud pushes the value into `tomcat.cfg`/`pmrdtm.cfg` and restarts DIS about 1.5-2 min later, possibly rolling it to a pending newer build in the same step; unlike host `.cfg` edits it survives version rolls ([L-AGENT-056](../agent/L-AGENT-056.md)). See 01 Secure Agent - Install, Run & Tune §6.1. Newer evidence: [L-AGENT-121](../agent/L-AGENT-121.md). Reported elsewhere (not probed here): a REST route for agent-group configuration, [L-AGENT-132](../agent/L-AGENT-132.md). Authenticate with your own REST session sent as the `USER_SESSION` cookie ([L-AGENT-126](../agent/L-AGENT-126.md)); never copy cookies out of a browser. The form is undocumented, and saving restarts DIS and kills every job on the agent ([L-AGENT-121](../agent/L-AGENT-121.md)): drain it first and keep a copy of the form you read.

# Evidence

A custom DIS Tomcat row plus a DTM JVM option were saved, read back, pushed by the cloud into `tomcat.cfg`/`pmrdtm.cfg`, and followed by an automatic DIS restart about 1.5 min later (2026-09-29)[^evidence]

[^evidence]: Field evidence
