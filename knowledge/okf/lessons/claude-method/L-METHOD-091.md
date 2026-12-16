---
type: "IDMC Lesson"
title: "Build an evidenced data-access map of every identity that can reach each store"
description: "For governance reviews, list every identity (AI agents and MCP servers, pipeline service accounts, CDC roles, BI connections, CRM apps) against every store (app databases, warehouse datasets, CRM, CDP) with its access l…"
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-091"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build an evidenced data-access map of every identity that can reach each store

For governance reviews, list every identity (AI agents and MCP servers, pipeline service accounts, CDC roles, BI connections, CRM apps) against every store (app databases, warehouse datasets, CRM, CDP) with its access level, the evidence (IAM roles, dataset ACLs, database grants, MCP configuration) and the gaps. Typical findings: BI connections running as a project owner, CDC roles holding DML rights, apps with project-wide read.

# Evidence

A 10-identity map with its gaps shown on a governance dashboard[^evidence]

[^evidence]: Field evidence
