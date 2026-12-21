---
type: "IDMC Lesson"
title: "The 'Generate Dictionaries' plan step saves dictionaries to CDQ before any Publish"
description: "When a generated rule needs a reference list (for example state names to codes), the plan step 'Generate Dictionaries' creates the dictionary in the CLAIRE project and folder while the rules are being generated, before…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-097"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The 'Generate Dictionaries' plan step saves dictionaries to CDQ before any Publish

When a generated rule needs a reference list (for example state names to codes), the plan step 'Generate Dictionaries' creates the dictionary in the CLAIRE project and folder while the rules are being generated, before the Publish prompt. Stopping at 'Don't Publish Rules' leaves the dictionary behind. Rule generation is therefore not side-effect-free: list DICTIONARY objects by update time afterwards and delete strays, or reuse them.

# Evidence

A DICTIONARY object appeared in the CLAIRE folder during generation, with the rule itself left unpublished[^evidence]

[^evidence]: Field evidence
