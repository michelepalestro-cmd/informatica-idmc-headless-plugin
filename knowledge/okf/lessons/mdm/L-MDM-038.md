---
type: "IDMC Lesson"
title: "Survivorship lives in the model; the record vocabulary is Record State plus Match Outcome"
description: "Survivorship (trust, source ranking, criteria) is configured in the business-entity model by an administrator; an ingest-time `trustScore` does not define it, and it is unproven that survivorship honours it at all."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-038"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Survivorship lives in the model; the record vocabulary is Record State plus Match Outcome

Survivorship (trust, source ranking, criteria) is configured in the business-entity model by an administrator; an ingest-time `trustScore` does not define it, and it is unproven that survivorship honours it at all. Documented record axes: Record State (active, pending, inactive, deleted) and Match Outcome (Auto-merged, Auto-merged with Approval, User Merged, User Merged with Approval, Not Merged); CONSOLIDATED, UNMERGED and MATCH_INDEXED are not documented terms. Vendor terminology: "master record" (not golden), "Text" (not String), entity-xref = source and patch records. Outbound is batch (egress jobs, match and export, business events). The C360 docs give no per-record IPU rate.

# Evidence

Customer 360 guide terminology and dashboards, checked against a design deck (2026-08-03) [doc][^evidence]

[^evidence]: Field evidence
