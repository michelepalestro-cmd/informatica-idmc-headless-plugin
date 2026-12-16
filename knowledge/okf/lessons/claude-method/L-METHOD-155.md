---
type: "IDMC Lesson"
title: "An object id in a designer URL resolves only in the org that owns it: find the owning org before concluding the mapping is unsaved or missing"
description: "A user pasted a Mapping Designer link (`.../diUI/products/integrationDesign/main/mapping/<id>/edit`)."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-155"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An object id in a designer URL resolves only in the org that owns it: find the owning org before concluding the mapping is unsaved or missing

A user pasted a Mapping Designer link (`.../diUI/products/integrationDesign/main/mapping/<id>/edit`). Looked up with the first login that matched the pod host, the id was not found, and the first answer guessed it was an unsaved draft and described the wrong org's connections. Several orgs (and sub-orgs) share one pod host, so the host does not identify the org. Search every stored org profile for the id (v3 objects or FRS lookup per login), or the local notes and export inventories that record ids, before answering; then answer from the owning org's real mapping and connections. Refines [L-AUTH-011](../auth/L-AUTH-011.md).

# Evidence

Id not found under two logins on the same pod; found in a third org's inventory; the corrected answer read that org's mapping and its connections (2026-10-19)[^evidence]

[^evidence]: Field evidence
