---
type: "IDMC Lesson"
title: "Do not call a SQL dedup layer a golden record or MDM in an Informatica conversation"
description: "In Informatica terms \"golden record\" and \"single source of truth\" mean MDM."
tags: ["mdm", "decision"]
x-idmc-id: "L-MDM-052"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-27"}]
stale_after: "2027-01-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not call a SQL dedup layer a golden record or MDM in an Informatica conversation

In Informatica terms "golden record" and "single source of truth" mean MDM. A warehouse pipeline that cleanses, standardises, DQ-scores and rule-deduplicates without MDM is better described as a trusted curated layer, and a CRM's unified profile is its own concept. Change the visible wording; identifiers can stay. CDQ Deduplicate does include basic rule survivorship (row- or field-based consolidation into a preferred record), so do not say it has none; what it lacks is source trust, cross-reference, history, unmerge and stewardship ([L-DQ-164](../dq-profiling/L-DQ-164.md)).

# Evidence

0 visible golden/MDM strings after a relabel of demo pages and dashboards (2026-09-27)[^evidence]

[^evidence]: Field evidence
