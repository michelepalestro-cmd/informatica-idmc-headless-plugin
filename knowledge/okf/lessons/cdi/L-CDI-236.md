---
type: "IDMC Lesson"
title: "Generated Normalizer transformations failed at the agent's DTM load; fan out with Expressions into a Union instead"
description: "A generated mapping with Normalizer transformations (5 occurring fields, and also with a single occurring 512-character field) imported as valid but failed when the agent loaded it: the session log showed only '<Error>…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-236"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generated Normalizer transformations failed at the agent's DTM load; fan out with Expressions into a Union instead

A generated mapping with Normalizer transformations (5 occurring fields, and also with a single occurring 512-character field) imported as valid but failed when the agent loaded it: the session log showed only '<Error> : [transformation< NRM_x > ]' and the run ended 'The DTM process terminated unexpectedly'. Replacing each Normalizer with one Expression per output row, fanned out from the same pipeline into a Union, ran successfully. This narrows the Normalizer entry of [L-CDI-204](../cdi/L-CDI-204.md): give every new transformation shape one small test run before relying on it.

# Evidence

runs 1 and 2 FAILED at DTM load; runs 3 and 4 SUCCESS after the Union rewrite (2026-10-08)[^evidence]

[^evidence]: Field evidence
