---
type: "IDMC Lesson"
title: "Swap a connection GUID in place (22 characters) and re-hash only the path-keyed lines"
description: "A connection swap inside a cloned mapping's IMF can be an in-place replacement: IDMC GUIDs are 22 characters, so offsets are preserved."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-028"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Swap a connection GUID in place (22 characters) and re-hash only the path-keyed lines

A connection swap inside a cloned mapping's IMF can be an in-place replacement: IDMC GUIDs are 22 characters, so offsets are preserved. After editing, recompute only the path-keyed SHA-256 lines of the changed entries in `exportPackage.chksum`. The opaque GUID-keyed lines could stay stale and the import still reported `checksumValid:true`.

# Evidence

import `checksumValid:true`; the cloned mapping ran SUCCESS 52/52[^evidence]

[^evidence]: Field evidence
