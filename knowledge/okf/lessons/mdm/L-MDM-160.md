---
type: "IDMC Lesson"
title: "An unranked field uses the entity's default source order"
description: "A verified-address source placed last in the entity's default ranking loses to every raw source on each field without its own ranking."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-160"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An unranked field uses the entity's default source order

A verified-address source placed last in the entity's default ranking loses to every raw source on each field without its own ranking. Give the address fields their own SourceRanking with its template, verified source first, and send only confirmed answers under that source.

# Evidence

26 fields changed, confirmed address wins in the test (2026-12-25)[^evidence]

[^evidence]: Field evidence
