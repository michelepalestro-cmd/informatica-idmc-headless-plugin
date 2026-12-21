---
type: "IDMC Lesson"
title: "Prove lineage from warehouse metadata when the graph cannot be read"
description: "When the lineage graph cannot be read programmatically, prove resolution source > bronze > silver > gold with probe fields: check each key column exists at every layer in the warehouse INFORMATION_SCHEMA and cross-check…"
tags: ["cdgc", "workaround"]
x-idmc-id: "L-CDGC-089"
x-idmc-kind: "WORKAROUND"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove lineage from warehouse metadata when the graph cannot be read

When the lineage graph cannot be read programmatically, prove resolution source > bronze > silver > gold with probe fields: check each key column exists at every layer in the warehouse INFORMATION_SCHEMA and cross-check the documented mapping edges. Governance overlays (worst failing DQ rule per node; a marketplace-requestable flag per node) can be built from catalog exports plus governance views, with no native overlay API.

# Evidence

3 of 3 probe fields resolved at every layer[^evidence]

[^evidence]: Field evidence
