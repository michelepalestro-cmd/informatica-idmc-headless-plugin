---
type: "IDMC Lesson"
title: "Vendor Asset Management CLI V2 reportedly exits 0 when an export or import fails"
description: "A community CLI's comparison page says the vendor's IICS Asset Management CLI V2 (KB DOC-18245) returns exit code 0 even when an export or import fails, and that it takes the password as a command-line argument."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-126"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Vendor Asset Management CLI V2 reportedly exits 0 when an export or import fails

A community CLI's comparison page says the vendor's IICS Asset Management CLI V2 (KB DOC-18245) returns exit code 0 even when an export or import fails, and that it takes the password as a command-line argument. A pipeline that gates on that tool's exit code can pass a failed deployment: check the v3 export/import job state (`GET /public/core/v3/export/<id>` or `/import/<id>`, state SUCCESSFUL) and the import log instead, and do not put passwords on a command line.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
