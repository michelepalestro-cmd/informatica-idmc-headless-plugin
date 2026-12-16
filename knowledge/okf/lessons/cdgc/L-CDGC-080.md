---
type: "IDMC Lesson"
title: "In the UI, AI 'Query' search can return 0 while Keyword search works"
description: "In some orgs the default CDGC AI search (type=Query) returns 0 results for everything while Keyword search (`cgsearch/<id>?query=<term>&type=Keyword` in the UI) works."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-080"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# In the UI, AI 'Query' search can return 0 while Keyword search works

In some orgs the default CDGC AI search (type=Query) returns 0 results for everything while Keyword search (`cgsearch/<id>?query=<term>&type=Keyword` in the UI) works. Use Keyword search for demos and scripted UI checks until AI search is confirmed in that org.

# Evidence

66 Keyword results vs 0 Query results for the same term[^evidence]

[^evidence]: Field evidence
