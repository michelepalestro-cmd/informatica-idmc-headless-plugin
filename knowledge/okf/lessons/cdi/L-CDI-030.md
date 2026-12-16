---
type: "IDMC Lesson"
title: "Checksum rules for an edited package (MigrationSvc_073)"
description: "`exportPackage.chksum` holds one `path=SHA256HEX` line per file: upper-case hex, with spaces in paths escaped as `\\ `."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-030"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Checksum rules for an edited package (MigrationSvc_073)

`exportPackage.chksum` holds one `path=SHA256HEX` line per file: upper-case hex, with spaces in paths escaped as `\ `. Replace only the lines of files you changed, including the line for `exportMetadata.v2.json` itself; otherwise the import fails with `MigrationSvc_073` "package has been modified". Keep every other line byte-identical, and drop the matching rows of the contents CSV when you remove an object.

# Evidence

`checksumValid:true` and SUCCESSFUL imports after each edit[^evidence]

[^evidence]: Field evidence
