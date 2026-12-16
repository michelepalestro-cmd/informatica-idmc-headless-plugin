---
type: "IDMC Lesson"
title: "'Internal error. The DTM process terminated unexpectedly' with an empty session log = the connection's login failed before the session; the reason is only in the agent's tomcat log"
description: "When a task fails with that message and its session log is ~70 bytes, the DTM never started the session: the agent failed to connect while reading the connection metadata and the DTM exited (exitCode 254)."
tags: ["connections", "triage"]
x-idmc-id: "L-CONN-109"
x-idmc-kind: "TRIAGE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Internal error. The DTM process terminated unexpectedly' with an empty session log = the connection's login failed before the session; the reason is only in the agent's tomcat log

When a task fails with that message and its session log is ~70 bytes, the DTM never started the session: the agent failed to connect while reading the connection metadata and the DTM exited (exitCode 254). The cause is in <agent>/apps/Data_Integration_Server/logs/tomcat/tomcat_<version>.log around the start time, for example 'SalesforceConnection_10122 Login failed ... Fault code [LOGIN_MUST_USE_SECURITY_TOKEN]'. Fix the login ([L-CONN-110](../connections/L-CONN-110.md)), not the mapping; the connection test from the same agent shows the same error. Newer evidence: [L-CONN-137](../connections/L-CONN-137.md).

# Evidence

2 tasks, same symptom, tomcat log shows the login fault then 'exitCode: 254'[^evidence]

[^evidence]: Field evidence
