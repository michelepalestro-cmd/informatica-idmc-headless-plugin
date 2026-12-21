---
type: "IDMC Lesson"
title: "Salesforce field precisions in a generated mapping: date is 10, datetime is 24; take them from the IDMC field metadata"
description: "When a mapping is generated without the designer, a Salesforce `date` field must be declared with precision 10 (scale 0) and a `datetime` field with precision 24 (L-CDI-245); the generic date/time default of 29 that oth…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-254"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce field precisions in a generated mapping: date is 10, datetime is 24; take them from the IDMC field metadata

When a mapping is generated without the designer, a Salesforce `date` field must be declared with precision 10 (scale 0) and a `datetime` field with precision 24 ([L-CDI-245](../cdi/L-CDI-245.md)); the generic date/time default of 29 that other connectors use was not accepted for Salesforce date fields. Read each field's precision and scale from the connection's own field metadata (the values the designer would import) instead of a type-wide default, and keep the Salesforce nativeType (date, datetime, currency, picklist). Refines [L-CDI-245](../cdi/L-CDI-245.md).

# Evidence

Rebuilt Salesforce-sourced tasks validated and ran after switching date fields to precision 10 (2026-10-16)[^evidence]

[^evidence]: Field evidence
