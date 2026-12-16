---
type: "IDMC Lesson"
title: "Asset name length limits by type (field guide): CDI 100, mappings 200, CAI connectors and connections 128, processes 80"
description: "A field naming guide gives these maximum name lengths: CDI connections, tasks, taskflows and schedules 100 characters, mappings 200, CAI service connectors and app connections 128, CAI processes 80; agent names are at m…"
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-317"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Asset name length limits by type (field guide): CDI 100, mappings 200, CAI connectors and connections 128, processes 80

A field naming guide gives these maximum name lengths: CDI connections, tasks, taskflows and schedules 100 characters, mappings 200, CAI service connectors and app connections 128, CAI processes 80; agent names are at most 100 (the agent form's `name` field has maxlength 100). Check a generated name against the limit before a create or import, and prefer short prefixes (`M_`, `TF_`, `SCH_`, `MP-`/`SP-` for master and sub-processes). Renaming CAI assets later is hard because designs reference each other by name. The guide dates from 2019: confirm a limit on your pod with one throwaway create.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
