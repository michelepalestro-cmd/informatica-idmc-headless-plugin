---
type: "IDMC Lesson"
title: "CLAIRE GPT rule recommendation: name the columns, or repository rules land on the wrong columns"
description: "'Recommend data quality rules for the `<db>` table `<table>`.' lets CLAIRE pick the critical data elements itself, and it then pairs rules from the org's rule repository with them loosely: in one run 7 of 12 recommendat…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-086"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT rule recommendation: name the columns, or repository rules land on the wrong columns

'Recommend data quality rules for the `<db>` table `<table>`.' lets CLAIRE pick the critical data elements itself, and it then pairs rules from the org's rule repository with them loosely: in one run 7 of 12 recommendations were nonsense (a ZIP-format rule on an id column, a phone-format rule on a confirmation code, email and tier rules on a boolean flag). Naming the columns makes them the critical data elements: '…for the `<c1>`, `<c2>`, … columns of the `<db>` table `<table>`.' put every rule on its matching column in two runs. Open the 'Recommended Data Quality Rules' card (rule, description, dimension, associated data element) before typing 'Accept all the recommended rules': accepted pairs become active rule instances at once, and a misbound one scores 0 and drags the asset's score down (delete it, [L-CDGC-144](../cdgc/L-CDGC-144.md), then re-accept with named columns).

# Evidence

Three no-accept dry runs with the recommendation card read, then one steered accept (9 of 9 pairings correct in two runs)[^evidence]

[^evidence]: Field evidence
