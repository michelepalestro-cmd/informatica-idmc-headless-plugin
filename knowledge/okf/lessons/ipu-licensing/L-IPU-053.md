---
type: "IDMC Lesson"
title: "Prove an entitlement gap between two orgs with an engine diff and a selection-list diff"
description: "For each org read `GET /api/v2/agent/details/<agentId>` and list `agentEngines[].agentEngineStatus.appname` + status, then `GET <pod>/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` (header IDS-SESSION-ID) and l…"
tags: ["ipu-licensing", "probe"]
x-idmc-id: "L-IPU-053"
x-idmc-kind: "PROBE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove an entitlement gap between two orgs with an engine diff and a selection-list diff

For each org read `GET /api/v2/agent/details/<agentId>` and list `agentEngines[].agentEngineStatus.appname` + status, then `GET <pod>/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` (header IDS-SESSION-ID) and list `services` + `additionalServices` with `enabled`. An engine that one org runs and the other lacks, whose service is not even offered in the other org's selection list, cannot be enabled by any admin in that org: it is a licence ask. Example engines seen missing this way: `IDMC_Data_Gateway_Service` (CLAIRE GPT 'Query the data', [L-AGENT-051](../agent/L-AGENT-051.md)), `AIAgentRuntime`, `Domain_Management_App`, `DVProcessor`, `PC2CDI_Modernization_App`. The org's licence records (customLicenses / assignedEditions) carry only opaque ids and cannot answer the question.

# Evidence

Two-org engine and selection diff (2026-09-30)[^evidence]

[^evidence]: Field evidence
