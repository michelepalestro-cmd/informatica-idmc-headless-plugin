---
type: "IDMC Lesson"
title: "CLAIRE GPT lives on its own hosts: check EffectiveLicenses and a live query, not data360 404s"
description: "Probes of /data360/claire-gpt/*, /copilot/* and /ai/* on `idmc-api.<domain>` returned 404 and were misread as 'not entitled'."
tags: ["claire-mcp", "overturned", "404", "HTTP 201"]
x-idmc-id: "L-MCP-050"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT lives on its own hosts: check EffectiveLicenses and a live query, not data360 404s

Probes of /data360/claire-gpt/*, /copilot/* and /ai/* on `idmc-api.<domain>` returned 404 and were misread as 'not entitled'. CLAIRE GPT is served at `claire-gpt.<domain>.informaticacloud.com` (the UI), with a conversation API on `claire-gpt-api.<domain>`. The v3 login products[] list can show only 'Integration Cloud' while it works: check the identity-service login's EffectiveLicenses (CLAIRE GPT, clairegpt.core, ai.agent.engineering.designer), effectiveRoles and feature.clairegpt.* flags, then prove it with one live question (HTTP 201 with a grounded answer). Engine evidence and licence evidence conflicted in July; reconcile per org.

# Evidence

Live chat HTTP 201 with a grounded catalog answer, and EffectiveLicenses listing CLAIRE GPT (2026-07-09); 70 tested runs in another org (2026-09-28/29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-076](../claire-mcp/L-MCP-076.md)
