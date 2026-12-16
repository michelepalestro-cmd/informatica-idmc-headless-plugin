---
type: "IDMC Lesson"
title: "Tune a CLAIRE intelligent structure model headless: flip the model editor's switches inside the model JSON, then create it"
description: "The model string the structure-discovery service returns (`aModelString`) is `<header>|<base64 of zlib-compressed JSON>`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-297"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tune a CLAIRE intelligent structure model headless: flip the model editor's switches inside the model JSON, then create it

The model string the structure-discovery service returns (`aModelString`) is `<header>|<base64 of zlib-compressed JSON>`. Decode it, walk `rmodel.script.statementChildren`, and apply the editor's own switches before saving: (1) for each top-level details group with `projectToSeparateGroup` = "1", set it to "0" so its fields join the document's row (one row per document; repeating tables of type ARRAY keep their own group, one row per line); (2) for each free-text node (`blob*`, statementType STRING), set `isExport` = "1" and `projectToSeparateGroup` = "0" so the text CLAIRE left out reaches an output port and an Expression can parse it. Re-encode (zlib, base64, same header) and continue the normal create flow ([L-CDI-223](../cdi/L-CDI-223.md)). This recovered fields the default discovery dropped (vendor id, tax id, remit e-mail, account number, auto-renew) without custom code. Refines [L-CDI-223](../cdi/L-CDI-223.md).

# Evidence

6 models tuned and created; one parsing mapping then structured 27 of 27 documents (PDF, XLSX, CSV) into 124 rows with 0 Unidentified and 0 failed rows, run twice (2026-10-07)[^evidence]

[^evidence]: Field evidence
