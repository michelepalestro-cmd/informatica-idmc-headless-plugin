---
type: "IDMC Lesson"
title: "Moving a cleaning rule from MDM to the mapping can change its result: test each rule in the engine that will run it"
description: "The same rule specification runs in two engines, inside MDM enrichment and inside a Data Integration mapping, and they are not equal (L-DQ-177)."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-146"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Moving a cleaning rule from MDM to the mapping can change its result: test each rule in the engine that will run it

The same rule specification runs in two engines, inside MDM enrichment and inside a Data Integration mapping, and they are not equal ([L-DQ-177](../dq-profiling/L-DQ-177.md)). Prove a rule with a file-to-file mapping that reads real records plus injected faults, and compare every row with separate code. Compare the whole value: a check for street words passed while the house number was gone.

# Evidence

A rule right inside MDM damaged 115,020 of 300,000 test addresses when run in the mapping, and a partial check reported all clean (2026-12-24)[^evidence]

[^evidence]: Field evidence
