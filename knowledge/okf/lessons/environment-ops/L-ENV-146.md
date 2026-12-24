---
type: "IDMC Lesson"
title: "A local Control Tower serves new pages with old routes until it is restarted"
description: "The tower reads its HTML from disk on every request but loads its Python routes once at start-up."
tags: ["environment-ops", "gotcha", "404"]
x-idmc-id: "L-ENV-146"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A local Control Tower serves new pages with old routes until it is restarted

The tower reads its HTML from disk on every request but loads its Python routes once at start-up. After the code changes, the browser shows the new page (new tabs and views) while the API calls those views make return 404 `{"error": "no such path"}`, so a tab looks empty. Compare the server process start time with the files' modified times; restart the server after any Python change.

# Evidence

Dictionary tab empty; /api/catalog/summary 404; server started 1 h before the route was added; restart fixed it[^evidence]

[^evidence]: Field evidence
