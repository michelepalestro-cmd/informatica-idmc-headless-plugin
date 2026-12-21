---
type: "IDMC Lesson"
title: "DELETE of a Published term can report success while the term stays"
description: "`DELETE .../data360/content/v1/assets/<identity>?scheme=internal` on a Published business term returned \"deleted\" while the term stayed in search."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DELETE of a Published term can report success while the term stays

`DELETE .../data360/content/v1/assets/<identity>?scheme=internal` on a Published business term returned "deleted" while the term stayed in search. Verify every delete with a search read-back. If a term persists, rename it "<name> (retired duplicate)" with a pointer to its replacement, move it out of Published, or remove it in the UI. Domain and term deletes during a later cleanup were reported done, so the outcome may depend on lifecycle state; the read-back is the only reliable signal.

# Evidence

Term still searchable after the API reported it deleted[^evidence]

[^evidence]: Field evidence
