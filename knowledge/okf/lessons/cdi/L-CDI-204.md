---
type: "IDMC Lesson"
title: "Transformations proven headless with a spec-to-IMF generator, and where their IMF shapes come from"
description: "A generator (spec JSON -> IMF JSON -> DTEMPLATE package -> v3 import -> mapping task -> run) built and ran real multi-transformation mappings with Source, Target, Filter, Expression (variable ports), Sorter, Joiner (nor…"
tags: ["cdi", "recipe", "HTTP 400", "REPO_36004"]
x-idmc-id: "L-CDI-204"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Transformations proven headless with a spec-to-IMF generator, and where their IMF shapes come from

A generator (spec JSON -> IMF JSON -> DTEMPLATE package -> v3 import -> mapping task -> run) built and ran real multi-transformation mappings with Source, Target, Filter, Expression (variable ports), Sorter, Joiner (normal, master outer, full outer, chained, sorted same-source self-join), Router, Aggregator (stacked), Union, Rank (top-N), Sequence Generator, connected and unconnected Lookup, Data Masking, Rule Specification, Cleanse, Deduplicate, Normalizer, mapplets, in-out parameters for incremental loads, and Update, Upsert, Delete and Data Driven writes on BigQuery and PostgreSQL targets. The class model lives in the Mapping Designer's JavaScript bundle (`cmd-all-<build>.min.js` and `cmd-webpack-<build>.min.js` under the designer's static path): search it for `infaw.template.T<Name>Generator` (`initTx`, `createDefaultGroups`). `GET https://<pod>.<domain>.informaticacloud.com/da/w3.imf/iclass/?infaToken=<icSessionId>` returns the class-header catalogue (HTTP 400 status but a real body, no property lists), and the masking techniques come from `infaw.saas.SaaSService.instance().getMaskRulesAsJSON()` evaluated inside a logged-in designer page (27 techniques). Shapes that ran: Union = plain groups Input1..n plus OutputGroup, with `inputGroups` = TmplUnionGroup {name, fieldMapping: {fields: [TxFieldMapping name=<incoming field>, txField=<ref to the output field>]}} (TmplUnionGroup is not a group: putting it in `groups` fails with a cast error); Rank = a DefaultGroup with `isTop`, `rankField`, `numOfRows` and `groupByFieldsList` (it adds RANKINDEX); Sequence = TmplGenerator with `midstream=true` and a GeneratorState `state` (it adds NEXTVAL; the start value was ignored and numbering began at 1); unconnected Lookup = no groups, `inputPortNames`, `lookupConditions`, `returnPortName`, `unconnected=true` and a warehouse adapter like a source's, called as `:LKP.<NAME>(arg)` in an Expression; Data Masking (TmplDmo) = `maskingType` with the human label ('Email address', 'Phone', 'SSN', 'Credit card', 'Key') and that rule's parameters, outputs `out_<field>`, format-preserving, and pass-through fields do not flow through it (link them around it); Rule Specification = the package must carry the asset (a mappingTemplate `references` entry of refType `frsDocument`, an `exportedObjects` RULE_SPECIFICATION entry and the objectRefs). A failed import leaves a broken shell that a later REUSE import picks up (REPO_36004): re-import under a new name. Copy the DQ assets a mapping references (cleanse, dedupe) in from another org by package import first, and harvest real IMF exemplars of each class by export ([L-CDI-035](../cdi/L-CDI-035.md)). For the Deduplicate match-field trap see [L-DQ-101](../dq-profiling/L-DQ-101.md). Still unproven headless: the Data Quality transformation and Update Strategy.

# Evidence

Every node type above ran in real jobs from scratch mappings (2026-09-30); three showcase mappings (21, 28 and 11 transformations, 16 types) tied to the reporting layer exactly; a suite of 9 complex scenarios passed exact two-way keyed diffs on a real Secure Agent (3 chained outer joiners 22,895 rows in 42 s; full-outer 2-key reconciliation 18,491 rows; sorted self-join 9,289 rows in 284 s; SCD2 with MD5; local-day lookups across a DST change) (2026-10-03)[^evidence]

[^evidence]: Field evidence
