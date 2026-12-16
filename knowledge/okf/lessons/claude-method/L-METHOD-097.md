---
type: "IDMC Lesson"
title: "A documented path that returns 404 means the capability is absent or unlicensed"
description: "Service-level 404s were read as absence without retrying on unlisted hosts."
tags: ["claude-method", "law", "404"]
x-idmc-id: "L-METHOD-097"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
status: "deprecated"
superseded_by: "/lessons/claude-method/L-METHOD-029.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A documented path that returns 404 means the capability is absent or unlicensed

Service-level 404s were read as absence without retrying on unlisted hosts. A free DNS sweep of the host family found the ingestion service live on the `-ing` host, which turned a whole-product "UI-only" verdict into a wrong-host error. Was believed to 2026-07-25; overturned by [L-METHOD-029](../claude-method/L-METHOD-029.md).

# Evidence

Service-level 404s never re-tried on other hosts[^evidence]

[^evidence]: Field evidence
