---
type: "IDMC Lesson"
title: "CLAIRE GPT prompt shapes that passed repeatedly"
description: "With a new conversation each time (answers in 47-112 s): 'What business terms are in the `<domain>` glossary domain?'; 'What does the business term `<X>` mean and where does its data come from?'; 'Which columns in the P…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-059"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT prompt shapes that passed repeatedly

With a new conversation each time (answers in 47-112 s): 'What business terms are in the `<domain>` glossary domain?'; 'What does the business term `<X>` mean and where does its data come from?'; 'Which columns in the Postgres table `<t>` contain personal data?'; 'Show the upstream lineage of the table `<t>`' (then click the LINEAGE card); 'Which `<SaaS>` objects are loaded from the `<warehouse>` table `<t>?`'; 'Which data quality checks fail in the `<warehouse>` view `<v>` in the `<dataset>` dataset? Query the data and explain the business risk of each failure.'; 'Who are the top 10 ... in the `<warehouse>` table `<t>` in the `<dataset>` dataset? Query the data.' (a chart plus Show Code). Pinning the dataset name improves stability. Order a set by stage: meaning, safety, trust, impact, quality, value, brief.

# Evidence

A pass/fail log per prompt over 70 runs[^evidence]

[^evidence]: Field evidence
