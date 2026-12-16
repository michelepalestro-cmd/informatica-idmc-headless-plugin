---
type: "IDMC Lesson"
title: "Two agent users on one host: catalog scans end PARTIAL_COMPLETED on a shared /tmp/poifiles directory"
description: "The catalog scanner (Metadata_Foundation_Agent) writes its Excel scan report through Apache POI into `/tmp/poifiles` (the JVMs use `/tmp` as `java.io.tmpdir`)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-150"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two agent users on one host: catalog scans end PARTIAL_COMPLETED on a shared /tmp/poifiles directory

The catalog scanner (Metadata_Foundation_Agent) writes its Excel scan report through Apache POI into `/tmp/poifiles` (the JVMs use `/tmp` as `java.io.tmpdir`). The first agent user that scans creates the directory with mode 755. A second agent on the same host, running as another OS user, then gets `AccessDeniedException` on it, and Metadata Extraction ends PARTIAL_COMPLETED with 'Total objects processed count <n> is the same as objects count with errors' although the objects were read; the first agent never sees the problem because it owns the directory. Make it shared like /tmp (`chmod 1777 /tmp/poifiles`), write-test it as both agent users, and look for other /tmp directories owned by the first agent user without group or other write. On a new shared host create the directory 1777 up front or give each agent its own `java.io.tmpdir`.

# Evidence

AccessDeniedException on /tmp/poifiles in the second agent's scanner log on every run of a BigQuery source (328 objects, all counted with errors); after chmod 1777 both agent users passed a write test and later scans of 155 and 656 objects completed[^evidence]

[^evidence]: Field evidence
