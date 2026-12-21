---
type: "IDMC Lesson"
title: "Rate an IDMC capability in three tiers: built in, built with IDMC assets and proven, or buildable but not yet built; headless-built mappings count as IDMC, not DIY"
description: "When comparing what IDMC can do (for example against MDM or a graph database), a capability Claude built as an IDMC mapping or taskflow over the REST APIs is IDMC-native, not custom code: the assets live, run and are mo…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-161"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-17"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rate an IDMC capability in three tiers: built in, built with IDMC assets and proven, or buildable but not yet built; headless-built mappings count as IDMC, not DIY

When comparing what IDMC can do (for example against MDM or a graph database), a capability Claude built as an IDMC mapping or taskflow over the REST APIs is IDMC-native, not custom code: the assets live, run and are monitored in IDMC. Use three tiers: built in (out of the box), built with IDMC assets and proven (deployed asset plus successful runs, checked in the live org before you claim it), and buildable in IDMC but not yet built. Reserve 'DIY' for code that runs outside IDMC (Python, Cypher, shell). Read back the live org before rating, because 'proven' needs a deployed asset and runs.

# Evidence

Customer 360 behaviour (fuzzy dedupe, survivorship, incremental golden sync, reverse ETL) built headless and validated live; reviewers had labelled it DIY[^evidence]

[^evidence]: Field evidence
