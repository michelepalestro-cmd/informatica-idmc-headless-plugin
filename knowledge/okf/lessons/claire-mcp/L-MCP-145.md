---
type: "IDMC Lesson"
title: "Segment batching per intent, and which segments apply to which asset family"
description: "Batch segments per intent: TRUST_ASSESSMENT [selfAttributes, stakeholdership, glossary]; RELATIONSHIPS [hierarchy, neighborhood]; SENSITIVITY [hierarchy, dataClassification]; FIELD_MEANING [hierarchy] on the parent, the…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-145"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Segment batching per intent, and which segments apply to which asset family

Batch segments per intent: TRUST_ASSESSMENT [selfAttributes, stakeholdership, glossary]; RELATIONSHIPS [hierarchy, neighborhood]; SENSITIVITY [hierarchy, dataClassification]; FIELD_MEANING [hierarchy] on the parent, then [glossary, selfAttributes] per child; FIELD_RELIABILITY adds neighborhood (DQ-rule links) to glossary and selfAttributes. dataClassification applies only to technical assets; hierarchy works on the technical chain and on Domain > SubDomain. A declared join shows both as a PK/FK child in hierarchy and as a core.PKFK edge in neighborhood; RelatedTo is catalog-inferred, and a name-only match is merely possible. Refines [L-MCP-134](../claire-mcp/L-MCP-134.md).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
