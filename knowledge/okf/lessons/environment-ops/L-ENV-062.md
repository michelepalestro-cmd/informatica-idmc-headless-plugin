---
type: "IDMC Lesson"
title: "Tableau: one serial connection check per embedded BigQuery datasource makes big live workbooks slow to open; serve an extract copy"
description: "Opening any view of a live workbook with dozens of embedded BigQuery datasources runs one `SELECT 1 AS CheckBillableProject` per connection, in series, before the first data query: 34 connections cost about 105 s of a 1…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau: one serial connection check per embedded BigQuery datasource makes big live workbooks slow to open; serve an extract copy

Opening any view of a live workbook with dozens of embedded BigQuery datasources runs one `SELECT 1 AS CheckBillableProject` per connection, in series, before the first data query: 34 connections cost about 105 s of a 132 s open, while the data queries took 15 s. Faster SQL or caching cannot fix it. A pruned copy published as an extract opens in about 8 s and keeps working when the OAuth credential expires (views never touch the warehouse); refresh it on new data within the site's backgrounder budget.

# Evidence

live 132 s vs extract copy 8 s; 37 of 37 datasources extracts[^evidence]

[^evidence]: Field evidence
