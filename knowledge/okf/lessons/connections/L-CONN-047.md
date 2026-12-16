---
type: "IDMC Lesson"
title: "JDBC V2 credential attributes are username and password, from its manifest"
description: "The JDBC V2 attribute names are `username`, `password` and `additionalsecurityproperties` (lowercase), not `user`, and credentials do not belong in the JDBC URL."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-047"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 credential attributes are username and password, from its manifest

The JDBC V2 attribute names are `username`, `password` and `additionalsecurityproperties` (lowercase), not `user`, and credentials do not belong in the JDBC URL. Read them from `CCIManifest.txt` or the plugin XML ([L-CONN-003](../connections/L-CONN-003.md)) instead of copying field names from other connectors; `user` silently does nothing.

# Evidence

Manifest read (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-078](../connections/L-CONN-078.md)
