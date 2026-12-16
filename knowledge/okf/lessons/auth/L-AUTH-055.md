---
type: "IDMC Lesson"
title: "Make the shared IDMC client org-aware when two orgs are in play"
description: "Give the shared client one switch (an environment variable such as `IDMC_ORG=source|target`, else a switch file, else a default), a creds file, a session cache and a login host per org, and default it to the new org aft…"
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-055"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make the shared IDMC client org-aware when two orgs are in play

Give the shared client one switch (an environment variable such as `IDMC_ORG=source|target`, else a switch file, else a default), a creds file, a session cache and a login host per org, and default it to the new org after a cutover so reads of the old org need an explicit login at its own domain. Scripts pinned to one org assert the selected org before any call, and a migration library can make the source org read-only (any non-GET raises unless explicitly overridden; export POSTs allowed). Flipping a host to the other org is then one write plus remapped id files.

# Evidence

About 19 host files and the MCP clients flipped at cutover; org-aware wrapper tests 11/11 (2026-09-28)[^evidence]

[^evidence]: Field evidence
