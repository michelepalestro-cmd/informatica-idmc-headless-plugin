---
type: "IDMC Lesson"
title: "Promotion manifest guards for export and import"
description: "Write a manifest beside each exported zip (source env and org, job, object list, sha256 of the package)."
tags: ["migration", "pattern"]
x-idmc-id: "L-MIG-116"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Promotion manifest guards for export and import

Write a manifest beside each exported zip (source env and org, job, object list, sha256 of the package). The import tool previews by default. It refuses a package from the same org as the target (promotion) and a package outside the export directory, and refuses when the checksum no longer matches the manifest. It exports the target's own pre-change copy first, so rollback re-imports that copy, and rollback refuses packages from other orgs.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
