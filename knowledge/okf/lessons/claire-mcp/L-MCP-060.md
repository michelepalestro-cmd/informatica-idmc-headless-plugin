---
type: "IDMC Lesson"
title: "'Query the data' runs through a Secure Agent's data gateway, which parses keys strictly"
description: "CLAIRE GPT's NL-to-SQL execution on a warehouse goes through a runtime environment of the org, so stopping that agent breaks the data prompts (lineage and glossary keep working): keep it running for a demo."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-060"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Query the data' runs through a Secure Agent's data gateway, which parses keys strictly

CLAIRE GPT's NL-to-SQL execution on a warehouse goes through a runtime environment of the org, so stopping that agent breaks the data prompts (lineage and glossary keep working): keep it running for a demo. The data gateway parsed the warehouse connection's private key more strictly than CDI: a stripped base64 key that CDI accepted gave 'Invalid PKCS#8 data', while the full PEM with literal backslash-n escapes worked on that pod. Key formats are pod- and engine-dependent, so test each consumer.

# Evidence

Warehouse queries failed until the key change (2026-09-25); an agent-stop step was cancelled to keep the path alive[^evidence]

[^evidence]: Field evidence
