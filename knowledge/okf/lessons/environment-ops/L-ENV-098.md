---
type: "IDMC Lesson"
title: "Editing a single-file Docker bind mount with sed -i does not reach the running container"
description: "`sed -i` writes a new file (new inode); a container that bind-mounts that one file keeps the old inode, so a reload inside the container still reads the old text."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-098"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Editing a single-file Docker bind mount with sed -i does not reach the running container

`sed -i` writes a new file (new inode); a container that bind-mounts that one file keeps the old inode, so a reload inside the container still reads the old text. Edit in place (`cat new > file`) or restart the container; validate the new config before the restart, because a bad value then puts the container into a restart loop.

# Evidence

nginx -T inside the container still showed the old value after sed -i + reload; a restart picked up the new file (2026-11-01)[^evidence]

[^evidence]: Field evidence
