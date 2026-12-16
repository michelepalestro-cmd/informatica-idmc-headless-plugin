---
type: "IDMC Lesson"
title: "External ids embed the catalog source id, and domain numbers differ per org"
description: "Every harvested asset's externalId starts with its catalog source id: the root is `<csId>://<csId>~core.Resource`, then `...~com.infa.odin.models.relational.Database|Schema|Table|View|Column`."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-058"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# External ids embed the catalog source id, and domain numbers differ per org

Every harvested asset's externalId starts with its catalog source id: the root is `<csId>://<csId>~core.Resource`, then `...~com.infa.odin.models.relational.Database|Schema|Table|View|Column`. Recreating a source (another org, or delete and recreate) gives new ids, so map old to new by replacing the source-id prefix, and try both the `Table` and the `View` suffix because the same object can be cataloged as either. `DOM-<n>` numbers and internal identities also differ per org: read them from per-org configuration, never hard-code them.

# Evidence

A target dry run found 33 terms and 6 classifications once the ids came from per-org config[^evidence]

[^evidence]: Field evidence
