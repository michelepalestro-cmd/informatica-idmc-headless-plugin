---
type: "IDMC Lesson"
title: "MDM SaaS: register a custom entity in the Business Application in order Search, Pages, Model"
description: "A custom entity is invisible to C360 File Import and the C360 UI until it is associated with the Business Application, which needs a Search Layout component, a View/Edit page and a Create page first."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-102"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS: register a custom entity in the Business Application in order Search, Pages, Model

A custom entity is invisible to C360 File Import and the C360 UI until it is associated with the Business Application, which needs a Search Layout component, a View/Edit page and a Create page first. Assign them on the Search tab, then Pages (View and Edit, then Create), then the Model tab; saving Model first fails with 'Cannot save the changes because <Entity> has no Search Layout assigned'. Remove in the reverse order (Model first). The Business Application asset lives in the Customer360 project folder, not the entity's folder.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
