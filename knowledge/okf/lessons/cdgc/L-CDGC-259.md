---
type: "IDMC Lesson"
title: "CDGC bulk-import template rules that fail silently"
description: "Sheet names and column order must match the template exactly (positional read), Operation is Create, Update or Delete, Lifecycle is Draft, In Review, Published or Obsolete, booleans are lower-case, and parents are writt…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-259"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC bulk-import template rules that fail silently

Sheet names and column order must match the template exactly (positional read), Operation is Create, Update or Delete, Lifecycle is Draft, In Review, Published or Obsolete, booleans are lower-case, and parents are written 'Name | Reference ID'. Stakeholder email columns must hold real org users, or the import fails with no clear error; relationships must use Reference IDs (display names fail silently). A Business Term takes only 'Parent: Subdomain'. A Data Set's 'Parent: System' auto-creates the strategic-source relationship, so repeating it in the relationships file aborts the batch with 'Parent already exists'. Reference ID prefixes that collide with auto-generated ones (BT-) are rejected.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
