---
type: "IDMC Lesson"
title: "Standardized match-key columns left blank on held (provisional) rows made half a golden table unmatchable: millions were exact duplicates of confirmed entities by raw address"
description: "The matcher keyed on standardized address columns, but those columns were empty on every provisional row, so about half of the golden table stayed provisional and could never merge."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-088"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-12"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Standardized match-key columns left blank on held (provisional) rows made half a golden table unmatchable: millions were exact duplicates of confirmed entities by raw address

The matcher keyed on standardized address columns, but those columns were empty on every provisional row, so about half of the golden table stayed provisional and could never merge. Matching the same rows on the raw normalized address found millions of provisional-address rows equal to a confirmed entity's region + address and millions more provisional rows equal to a confirmed business key (well over ten million likely unmerged duplicates). Add a gate that fails the run when any row entering matching has a blank match key, and profile match-key completeness per scope (region, source) before every match run. Refines [L-DQ-145](../dq-profiling/L-DQ-145.md).

# Evidence

Golden table of a few hundred million rows; about half provisional, mostly provisional-address and provisional-key rows with a smaller source-id-only share; standardized address blank on 100% of provisional rows[^evidence]

[^evidence]: Field evidence
