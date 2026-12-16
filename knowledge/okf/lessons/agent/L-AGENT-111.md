---
type: "IDMC Lesson"
title: "Reinstalling an agent on the same host into the same runtime environment reuses the existing agent id"
description: "`consoleAgentManager.sh configureTokenWithRuntime <user> <token> <runtimeEnvironment>` from a fresh install directory on the same host registered as the existing (stopped) agent id in that runtime environment: the regis…"
tags: ["agent", "recipe", "403", "REPO_38225"]
x-idmc-id: "L-AGENT-111"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reinstalling an agent on the same host into the same runtime environment reuses the existing agent id

`consoleAgentManager.sh configureTokenWithRuntime <user> <token> <runtimeEnvironment>` from a fresh install directory on the same host registered as the existing (stopped) agent id in that runtime environment: the registration matched the host name. Connections bound to the runtime environment needed no edit and tested green on the new install. Move the old install directory aside afterwards so nothing can start two installs with one id. A separate `DELETE /api/v2/agent/<id>` is refused with 403 REPO_38225 while the agent is the only member of a runtime environment that connections or tasks use, and `POST /api/v2/agent/<id>` (rename) returns 405. Newer evidence: [L-AGENT-120](../agent/L-AGENT-120.md).

# Evidence

Fresh install, same host name, same runtime environment: agent id unchanged, all engines RUNNING in about 5 minutes, two JDBC V2 connections tested green without edits[^evidence]

[^evidence]: Field evidence
