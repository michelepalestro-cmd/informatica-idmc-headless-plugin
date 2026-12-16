---
type: "IDMC Lesson"
title: "Tableau: text that is too wide renders as ####; concurrent publishes 503; a slow publish POST often never returns"
description: "A KPI tile whose title is wider than its zone renders the whole label as '####' (keep tile titles within the neighbour's length, about 31 characters for a 190 px tile)."
tags: ["environment-ops", "gotcha", "HTTP 503"]
x-idmc-id: "L-ENV-063"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau: text that is too wide renders as ####; concurrent publishes 503; a slow publish POST often never returns

A KPI tile whose title is wider than its zone renders the whole label as '####' (keep tile titles within the neighbour's length, about 31 characters for a 190 px tile). Two publishes at once on one site can fail with HTTP 503 'upstream connect error' (serialize publishes, including extract rebuilds). A 1.5 MB workbook POST takes 15-20 minutes and often never returns client-side: guard on the workbook's updatedAt before publishing and poll it afterwards. A browser save rewrites the whole TWB in a newer format (relations duplicated, CDATA-wrapped SQL), so compare normalized SQL/zones/text, not bytes.

# Evidence

#### fixed by a 31-char title; one 503 retried OK; 8 guarded publishes[^evidence]

[^evidence]: Field evidence
