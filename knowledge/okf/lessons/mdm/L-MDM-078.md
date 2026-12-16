---
type: "IDMC Lesson"
title: "One asset, many ids: build the alias crosswalk before mastering a versioned registry"
description: "In a captured model registry the same model showed up under three identities: the registry name (family:scope), the artifact file name (scope.asof-date.ext) and the legacy table that logged its evaluations, and some cap…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-078"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# One asset, many ids: build the alias crosswalk before mastering a versioned registry

In a captured model registry the same model showed up under three identities: the registry name (family:scope), the artifact file name (scope.asof-date.ext) and the legacy table that logged its evaluations, and some captured rows used a source table name as the model id with the capture run as the version. Every join between versions, artifacts, evaluations and deployments came back empty. Build the asset alias crosswalk first (pattern rules plus a steward list for the rest), then master family -> asset -> version with one champion per scope, and gate on artifacts and evaluations that map to no version.

# Evidence

65 version ids vs 284 artifact ids (258 matching no version) and 40 evaluation ids (none matching); artifacts themselves complete (487/487 chunk sets) (2026-11-02)[^evidence]

[^evidence]: Field evidence
