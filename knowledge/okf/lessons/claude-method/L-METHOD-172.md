---
type: "IDMC Lesson"
title: "Document CAI assets token-efficiently: script-extract the XML, give the model only long XQuery expressions"
description: "Documenting a process or taskflow is mostly mechanical (interface tables, step graph, invoked services and subflows, short field copies)."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-172"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Document CAI assets token-efficiently: script-extract the XML, give the model only long XQuery expressions

Documenting a process or taskflow is mostly mechanical (interface tables, step graph, invoked services and subflows, short field copies). A stdlib parser turns the export into a full facts.json for a renderer and a small brief.json for the model containing only name, description, step titles, dependencies and the assignment expressions longer than 3 lines (often an 80-90% context reduction). The model writes only an overview and one-line intent summaries per long expression; a template renders Markdown with a mermaid flowchart from the link graph. Staleness: compare the doc's last-modified line to ModificationDate in the XML and re-summarize only changed long expressions. Branch labels come from the enclosing container title, so fault and success paths under one decision need hand labels.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
