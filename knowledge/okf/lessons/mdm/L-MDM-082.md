---
type: "IDMC Lesson"
title: "Verify that sources actually conflict before designing an MDM survivorship demo: two stores were a byte-identical mirror, so survivorship had nothing to decide"
description: "An MDM plan was built on 'MDM reconciles the warehouse against the document store'."
tags: ["mdm", "process"]
x-idmc-id: "L-MDM-082"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify that sources actually conflict before designing an MDM survivorship demo: two stores were a byte-identical mirror, so survivorship had nothing to decide

An MDM plan was built on 'MDM reconciles the warehouse against the document store'. An adversarial check of 800 records x 22 fields found the two stores were a byte-identical copy of the same upstream data (0 divergence, no record with more than one source), so a conflict-survivorship demo would have fired on nothing. Measure overlap and per-field divergence between candidate sources first; if none, design a single-source mechanics track (1:1, fuzzy off) and a separate real two-source track on a small area. The same review removed claims that were not in evidence: a 'percent headless' figure, undocumented record-state tokens, and a per-call address limit that does not exist; pin such terms against a live record read and the product documentation.

# Evidence

0 divergence across 800 x 22 fields; plan rebuilt as a single-source track of about 100k rows plus a small two-source track (2026-08-03)[^evidence]

[^evidence]: Field evidence
