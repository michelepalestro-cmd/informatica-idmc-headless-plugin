---
type: "IDMC Lesson"
title: "Code task API: submit a Scala Spark JAR to an advanced cluster via /disnext/api/v1/CodeTask"
description: "Vendor docs: `POST <serverUrl>/disnext/api/v1/CodeTask` with header `IDS-SESSION-ID` and body {codeTaskName, runtimeEnvironmentName, codeExecutionParameters:{agentGroupId, logLevel (none|terse|normal|verboseInitializati…"
tags: ["cdi", "route"]
x-idmc-id: "L-CDI-319"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Code task API: submit a Scala Spark JAR to an advanced cluster via /disnext/api/v1/CodeTask

Vendor docs: `POST <serverUrl>/disnext/api/v1/CodeTask` with header `IDS-SESSION-ID` and body {codeTaskName, runtimeEnvironmentName, codeExecutionParameters:{agentGroupId, logLevel (none|terse|normal|verboseInitialization|verboseData), sparkMainClass, sparkMainClassArgs[], sparkPrimaryResource (JAR), sparkJars[], sparkFiles[], advancedCustomProperties (escaped JSON string of spark.* props), overrideTaskTimeout (-1 = none)}} returns codeTaskId. Start with `POST .../CodeTask/Start` {codeTaskId} -> jobId; read config with `GET .../CodeTask/<codeTaskId>`; cancel with `PUT .../CodeTask/Cancel` {jobId}. agentGroupId wins when both it and runtimeEnvironmentName are given. Documented for AWS serverless or non-serverless advanced clusters only.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
