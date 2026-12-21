---
type: "IDMC Lesson"
title: "'Create a mapping to load these' gives an in-chat proposal only; mapplets are conversation artifacts"
description: "After an exploration answer, 'Create a mapping to load these <rows>.' produced an in-chat MAPPING ARTIFACT (a generated name, the source with the filter carried over, a placeholder target) with no save button, and nothi…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-108"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Create a mapping to load these' gives an in-chat proposal only; mapplets are conversation artifacts

After an exploration answer, 'Create a mapping to load these <rows>.' produced an in-chat MAPPING ARTIFACT (a generated name, the source with the filter carried over, a placeholder target) with no save button, and nothing appeared in the org. A one-shot 'Create a mapping from <table> to a new <warehouse> table' failed with 'Unable to identify all assets required for the mapping generation' because the target does not exist. Cleansing runs 'package' their logic as a reusable mapplet that lives only in the conversation (0 MAPPLET objects in the org). Artifact reuse in the same conversation works ('Show me the mapplet you generated and explain each step.'). Headless mapping authoring still goes through packages ([L-MCP-052](../claire-mcp/L-MCP-052.md)).

# Evidence

v3 object query by update time: 0 mappings, tasks or mapplets created after the runs[^evidence]

[^evidence]: Field evidence
