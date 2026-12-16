---
type: "IDMC Lesson"
title: "Tighten a fuzzy matcher with vetoes learned from hand-checked clusters: about 20,000 clusters shrank to 41 over ten model versions"
description: "The first probabilistic model on a regional dataset produced about 20,000 clusters, and 87 % of them spanned more than one source id, so address similarity alone was not identity."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-123"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tighten a fuzzy matcher with vetoes learned from hand-checked clusters: about 20,000 clusters shrank to 41 over ten model versions

The first probabilistic model on a regional dataset produced about 20,000 clusters, and 87 % of them spanned more than one source id, so address similarity alone was not identity. Each version came from hand-checking the previous version's clusters and adding one veto: two different live ids from an authoritative source are two entities, a differing suffix needs an equal name, unit tokens parsed in every position, a range on one side only is a mismatch, a master record never matches its own unit, numberless or zero house numbers are excluded, and multi-word names must end in the same word. Fuzzy name similarity is the weakest part: real near-namesakes (two streets one letter apart) outnumbered true spelling variants by about five to one. Expect the useful output to be small and keep every version's cluster count next to the change that produced it.

# Evidence

a production mastering build, 2026-10: model versions v5 to v15 on one region, cluster counts per version[^evidence]

[^evidence]: Field evidence
