---
type: "IDMC Lesson"
title: "A from-scratch CAI import gets new runtime asset ids: look the id up by path before asset/v1/update"
description: "Importing hand-built CAI assets into an org where they do not exist yet creates them under ids the org mints, not under the package GUIDs, so an `asset/v1/update` (secrets, access, Run On) aimed at the package GUID miss…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-152"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A from-scratch CAI import gets new runtime asset ids: look the id up by path before asset/v1/update

Importing hand-built CAI assets into an org where they do not exist yet creates them under ids the org mints, not under the package GUIDs, so an `asset/v1/update` (secrets, access, Run On) aimed at the package GUID misses. After the import, read the asset id by its path (asset status / FRS by name and folder) and use that; to change only a process later, re-import just the process XML (includeObjects limited to it, [L-CAI-136](../cai/L-CAI-136.md)) so the connection's secrets are not overwritten.

# Evidence

asset/v1/update needed the id looked up by path after the first import; process-only re-imports kept the connection secrets (2026-10-16)[^evidence]

[^evidence]: Field evidence
