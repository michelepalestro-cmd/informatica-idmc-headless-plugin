---
type: "IDMC Lesson"
title: "After a catalog-source rename, CLAIRE keeps the old resource name until that source is rescanned"
description: "A rename (L-CDGC-141) changes the source's name at once, but CLAIRE answers kept naming the old resource ('sourced from the \"`<old name>`\" resource') for that source until it was rescanned with Metadata Extraction; a so…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-147"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After a catalog-source rename, CLAIRE keeps the old resource name until that source is rescanned

A rename ([L-CDGC-141](../cdgc/L-CDGC-141.md)) changes the source's name at once, but CLAIRE answers kept naming the old resource ('sourced from the "`<old name>`" resource') for that source until it was rescanned with Metadata Extraction; a source rescanned earlier the same day already showed its new name. Rescan every renamed source before users see CLAIRE, and record the source's classifications before the rescan so you can prove they survived (they did with Metadata Extraction only; re-apply them if column identities change).

# Evidence

CLAIRE answers before and after a Metadata Extraction rescan of the renamed source[^evidence]

[^evidence]: Field evidence
