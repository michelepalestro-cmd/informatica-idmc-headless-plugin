---
type: "IDMC Lesson"
title: "A mapplet package's documentType is exactly 'DMAPPLET': 'MAPPLET' is rejected, and the import assigns a new id"
description: "A synthesized mapplet is a `<name>.DMAPPLET.zip` holding `mappletTemplate.json`, with `documentType` \"DMAPPLET\" (case-sensitive); \"MAPPLET\" is rejected by IDMC."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-256"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapplet package's documentType is exactly 'DMAPPLET': 'MAPPLET' is rejected, and the import assigns a new id

A synthesized mapplet is a `<name>.DMAPPLET.zip` holding `mappletTemplate.json`, with `documentType` "DMAPPLET" (case-sensitive); "MAPPLET" is rejected by IDMC. A REUSE import assigns the mapplet a new id, so look it up by name in its folder after the import and use that id in the calling mapping's mapplet transformation and in its package `assets` entry (type DMAPPLET, path /Explore/<project>/<folder>); an OVERWRITE re-import keeps the FRS GUID.

# Evidence

Generator deploys proven live (mapplet imported, resolved by name, called by a mapping that ran) (2026-10-04)[^evidence]

[^evidence]: Field evidence
