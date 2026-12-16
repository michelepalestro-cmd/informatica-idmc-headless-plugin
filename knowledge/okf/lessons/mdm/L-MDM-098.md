---
type: "IDMC Lesson"
title: "MDM SaaS: survivorship trust and DQ rules are applied at write time, never retroactively"
description: "Trust scores are computed when a record is created or updated and are not recalculated, so records loaded before survivorship is configured keep default behaviour until re-ingested; DQ rules likewise do not run retroact…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-098"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS: survivorship trust and DQ rules are applied at write time, never retroactively

Trust scores are computed when a record is created or updated and are not recalculated, so records loaded before survivorship is configured keep default behaviour until re-ingested; DQ rules likewise do not run retroactively. Configure survivorship, DQ and match (in that order) before the first load; recovery costs a re-ingest proportional to volume. Refines [L-MDM-038](../mdm/L-MDM-038.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
