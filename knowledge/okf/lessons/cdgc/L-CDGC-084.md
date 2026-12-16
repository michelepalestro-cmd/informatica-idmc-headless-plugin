---
type: "IDMC Lesson"
title: "Harvest GUID-keyed links and classifications before purging or replacing a source"
description: "Term links and accepted classifications attach to the asset GUIDs of one catalog source."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-084"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Harvest GUID-keyed links and classifications before purging or replacing a source

Term links and accepted classifications attach to the asset GUIDs of one catalog source. Before deleting or replacing a source, export a name-keyed manifest (asset path > terms, classifications) so they can be re-applied once the replacement is scanned; when names differ between the retired and live sources, match assets by column-set Jaccard similarity.

# Evidence

52 links and 231 classifications were keyed to a source about to be retired[^evidence]

[^evidence]: Field evidence
