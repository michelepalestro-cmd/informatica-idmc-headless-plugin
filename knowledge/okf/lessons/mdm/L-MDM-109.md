---
type: "IDMC Lesson"
title: "MDM SaaS data model: static field groups only, and mark Required sparingly"
description: "Dynamic field types cannot carry DQ or match rules, so use static field groups."
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-109"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS data model: static field groups only, and mark Required sparingly

Dynamic field types cannot carry DQ or match rules, so use static field groups. A Required field rejects every record that omits it, which breaks multi-source loads where each source fills different groups; the Source Primary Key is enforced regardless. A model save prompts about the search index only when the change touches searchable fields.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
