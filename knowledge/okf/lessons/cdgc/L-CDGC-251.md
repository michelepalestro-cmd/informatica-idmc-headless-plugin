---
type: "IDMC Lesson"
title: "Dataset trust score: 0-10 from six weighted factors with freshness bands"
description: "One get_asset_details call with [selfAttributes, stakeholdership, glossary], then score Certification +2, Lifecycle +2, Freshness +2, Documentation +2, Ownership +1, Glossary +1."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-251"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Dataset trust score: 0-10 from six weighted factors with freshness bands

One get_asset_details call with [selfAttributes, stakeholdership, glossary], then score Certification +2, Lifecycle +2, Freshness +2, Documentation +2, Ownership +1, Glossary +1. Freshness by age of the last modification: under 30 days +2, 30-90 +1.5, 90-180 +1, 180-365 +0.5, older 0. Labels: 8-10 production-ready, 5-7 sound with gaps, 3-4 use with caution, 0-2 not ready; show the per-factor scores.

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
