---
type: "IDMC Lesson"
title: "A catalog source cloned from another org keeps the old org's runtime inside its Data Profiling scope: catalog profiling then fails silently"
description: "A source cloned across orgs had its connection and its Runtime Settings runtime remapped (L-CDGC-015), but the `Data Profiling Scope` group in typeCapabilities still named the source org's runtime environment."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-217"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog source cloned from another org keeps the old org's runtime inside its Data Profiling scope: catalog profiling then fails silently

A source cloned across orgs had its connection and its Runtime Settings runtime remapped ([L-CDGC-015](../cdgc/L-CDGC-015.md)), but the `Data Profiling Scope` group in typeCapabilities still named the source org's runtime environment. Its catalog Data Profiling capability then failed with no message and no DTM session, alone or in a combined scan, while classic Data Profiling of the same tables worked. Remap the runtime in every Scope group too, and string-scan the whole body (capabilities and typeCapabilities) for old-org ids before the PUT. Refines [L-CDGC-015](../cdgc/L-CDGC-015.md).

# Evidence

Silent failures until the scope runtime was corrected; the next Data Quality/Profiling run COMPLETED 14/14 (2026-10-17)[^evidence]

[^evidence]: Field evidence
