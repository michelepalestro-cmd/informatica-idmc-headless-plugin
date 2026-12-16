---
type: "IDMC Lesson"
title: "A mapping whose Source query does all the work is not mastering: move survivorship, vocabularies and rules into transformations"
description: "A project with 54 mappings looked complete, but most were one-offs (one copy per scope, shard or table, none parameterized), and the mastering logic sat in the Source: a 35,738-character warehouse query doing survivorsh…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-081"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping whose Source query does all the work is not mastering: move survivorship, vocabularies and rules into transformations

A project with 54 mappings looked complete, but most were one-offs (one copy per scope, shard or table, none parameterized), and the mastering logic sat in the Source: a 35,738-character warehouse query doing survivorship, then one Rule Specification, an Expression and the Target. An 'address verification' shard had no Verifier at all. IDMC only moved rows, so the DQ assets did not run, lineage showed query -> table, and each change meant editing every copy. Test: if removing every transformation between Source and Target changes nothing the query does not already do, the mapping masters nothing. Keep the Source to select + scope filter + ORDER BY, and put the work in Cleanse/Verifier, Lookup or Dictionary, Rule Specification, Expression variable ports (match), sorted Aggregator (survivorship) and Router (steward queue). Use one parameterized mapping per table and archetype, plus one gates mapping and one taskflow. Newer evidence: [L-CDI-293](../cdi/L-CDI-293.md). Newer evidence: [L-MDM-086](../mdm/L-MDM-086.md).

# Evidence

Read-only export of 5 mappings: 4 had no Aggregator, Router, Sorter or Verifier and carried 2-36K chars of SQL; the golden-record stage mapping built the other way (sorted Aggregator + Rule Specifications + Router), like the Cleanse + Verifier stage before it, applied its rules in IDMC (2026-11-02)[^evidence]

[^evidence]: Field evidence
