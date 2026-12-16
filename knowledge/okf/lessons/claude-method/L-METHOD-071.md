---
type: "IDMC Lesson"
title: "Do not move or overwrite files a peer is using"
description: "With many sessions running, skip anything whose files changed in the last 20 minutes or so (moving a child also refreshes the folder mtime), protect files that recent scripts reference, and leave files that are open in…"
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-071"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not move or overwrite files a peer is using

With many sessions running, skip anything whose files changed in the last 20 minutes or so (moving a child also refreshes the folder mtime), protect files that recent scripts reference, and leave files that are open in Office where they are. Before writing a shared file, record its hash (or mtime and size) at read time and refuse to overwrite if it changed; for co-editing use compare-and-swap (re-stat just before an atomic replace, reload and retry on drift, guard on the full expected content, skip targets the peer already changed); edit shared deployed files from the live copy, three-way merge peers' live edits, and ship only the files you changed.

# Evidence

Content-hash gates prevented clobbering; 19 concurrent sessions during one cleanup with no collisions[^evidence]

[^evidence]: Field evidence
