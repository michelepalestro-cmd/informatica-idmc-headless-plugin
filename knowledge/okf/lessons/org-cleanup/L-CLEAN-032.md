---
type: "IDMC Lesson"
title: "The catalog-source management prefix is not routed on some orgs, so catalog-source delete is UI-only"
description: "In August the catalog-source DELETE returned an empty-body 404 on every host of one org while search worked with the same token."
tags: ["org-cleanup", "wall", "404"]
x-idmc-id: "L-CLEAN-032"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-20"}]
stale_after: "2026-12-18"
status: "deprecated"
superseded_by: "/lessons/org-cleanup/L-CLEAN-015.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The catalog-source management prefix is not routed on some orgs, so catalog-source delete is UI-only

In August the catalog-source DELETE returned an empty-body 404 on every host of one org while search worked with the same token. On the same org the prefix answered 200 later, and a REST DELETE purges a source (only the definition delete stays in the UI). Was believed 2026-08-20 to 2026-09-28; overturned by [L-CLEAN-015](../org-cleanup/L-CLEAN-015.md).

# Evidence

empty 404 with an identical bogus twin (2026-08-20)[^evidence]

[^evidence]: Field evidence
