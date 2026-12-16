---
type: "IDMC Lesson"
title: "MDM SaaS blank-canvas entity: generate search indexes before the first File Import"
description: "A blank-canvas entity has no search index, so File Import fails at its Index step with 'Cannot index the records."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-104"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS blank-canvas entity: generate search indexes before the first File Import

A blank-canvas entity has no search index, so File Import fails at its Index step with 'Cannot index the records. Recreate the indexes for the <entity> business entity and try again.' Create a job under New > Jobs > Generate Search Indexes or Match Keys with process MDMSearchIndex (or MDMSearchAndReportsIndex), add the entity, record type Source, then run it to Succeeded. Predefined entities and their copies already have indexes. Refines [L-MDM-031](../mdm/L-MDM-031.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
