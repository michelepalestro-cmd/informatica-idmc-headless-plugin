---
type: "IDMC Lesson"
title: "What a v3 package does not carry"
description: "Connection passwords (masked), schedules and their bindings, Secure Agents and runtime-environment service selections, CDGC content (catalog sources, glossary, links, classifications), object tags, DBMI deploy and start…"
tags: ["migration", "law"]
x-idmc-id: "L-MIG-017"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What a v3 package does not carry

Connection passwords (masked), schedules and their bindings, Secure Agents and runtime-environment service selections, CDGC content (catalog sources, glossary, links, classifications), object tags, DBMI deploy and start, CAI publish, profile rule occurrences, and every external caller's configuration (hard-coded ids and URLs). Plan each as its own step with a check: an import alone leaves nothing runnable.

# Evidence

nothing ran in the target after the import until those steps were done (2026-09-28)[^evidence]

[^evidence]: Field evidence
