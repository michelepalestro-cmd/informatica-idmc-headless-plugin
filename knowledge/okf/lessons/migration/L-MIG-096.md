---
type: "IDMC Lesson"
title: "Once an asset is source-controlled, an OVERWRITE package import of it needs a checkout first: make headless importers check out, import, then check in"
description: "After source control is enabled nothing is versioned until objects are checked in, and checking in one object makes its folder or project source-controlled."
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-096"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Once an asset is source-controlled, an OVERWRITE package import of it needs a checkout first: make headless importers check out, import, then check in

After source control is enabled nothing is versioned until objects are checked in, and checking in one object makes its folder or project source-controlled. From then on, source-controlled objects must be checked out to change them, and the import docs say an asset must be checked out to be overwritten, so a generator that rebuilds mappings with `POST /public/core/v3/import` and OVERWRITE will start failing. Make the importer read the package's exported objects, `POST /public/core/v3/lookup` their ids to find the controlled ones, `POST /public/core/v3/checkout` those, import, then `POST /public/core/v3/checkin`; call `/undoCheckout` when the import fails, and keep a switch that skips all of it on orgs without source control. Mapping edits deploy to their mapping tasks even when the tasks are not checked out, and undo checkout reverts to the last pulled version with no history.

# Evidence

Vendor asset-import and checkout pages (Jul 2026); a checkout-aware importer compiled and its lookup tested offline against a real package (2026-10-02). The org was not yet switched on, so the live error code for an import without checkout is unverified[^evidence]

[^evidence]: Field evidence
