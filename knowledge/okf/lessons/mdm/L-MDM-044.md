---
type: "IDMC Lesson"
title: "Degenerate addresses collapse distinct records under fuzzy rules; match deterministically on the business key"
description: "A fuzzy address rule (normalized address plus zip and city) would have collided on tens of thousands of distinct record groups: the unit was almost always empty and one degenerate address was shared by 306 distinct reco…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Degenerate addresses collapse distinct records under fuzzy rules; match deterministically on the business key

A fuzzy address rule (normalized address plus zip and city) would have collided on tens of thousands of distinct record groups: the unit was almost always empty and one degenerate address was shared by 306 distinct records. SSA-NAME3 populations are person and organization identity models, with no population for things such as parcels. For non-party entities, match deterministically on a real business key and measure collisions before enabling any fuzzy rule.

# Evidence

collision measurement over a sample of a few million records (2026-08-03); design decision, not run in MDM [plan][^evidence]

[^evidence]: Field evidence
