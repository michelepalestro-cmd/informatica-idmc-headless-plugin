---
type: "IDMC Lesson"
title: "An import is all-or-nothing, and `includeObjects` does not exclude objects from validation"
description: "If one object fails validation, the whole import fails (`MigrationSvc_031 'Import failed."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-012"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An import is all-or-nothing, and `includeObjects` does not exclude objects from validation

If one object fails validation, the whole import fails (`MigrationSvc_031 'Import failed. Correct the errors in the Select Assets section and try again.'`) and every other object reports 'Object skipped because of previous failures'. Listing only some objects in `includeObjects` does not stop the others from being validated. Remove the failing objects from the package itself and import them separately.

# Evidence

5 failures rolled back 180 objects; the edited package imported (2026-09-28)[^evidence]

[^evidence]: Field evidence
