---
type: "IDMC Lesson"
title: "CLAIRE GPT mapping generation is UI-only"
description: "'Generate a mapping' works inside the Data Integration designer canvas, and the result must be saved there; /saas/public/core/v3/copilot returns 404 and there is no headless route."
tags: ["claire-mcp", "wall", "404"]
x-idmc-id: "L-MCP-052"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT mapping generation is UI-only

'Generate a mapping' works inside the Data Integration designer canvas, and the result must be saved there; /saas/public/core/v3/copilot returns 404 and there is no headless route. In the CLAIRE GPT chat, 'create a mapping that reads ... writes ...' failed to resolve catalog names ('Unable to locate either table'). Headless mapping authoring goes through packages instead.

# Evidence

404s on the copilot and mapping routes (2026-07-04); a failed chat prompt (2026-09-28)[^evidence]

[^evidence]: Field evidence
