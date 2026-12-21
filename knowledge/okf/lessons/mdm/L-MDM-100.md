---
type: "IDMC Lesson"
title: "MDM SaaS custom entity: Subscribed Record Type and Business ID Format lock once records exist"
description: "Subscribed Record Type (Customer B2C, Customer B2B, Healthcare Professional, Product 360, Supplier/Vendor, Custom Domain, Supporting Entity, Assign Later) drives consumption tracking against the subscription and cannot…"
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-100"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS custom entity: Subscribed Record Type and Business ID Format lock once records exist

Subscribed Record Type (Customer B2C, Customer B2B, Healthcare Professional, Product 360, Supplier/Vendor, Custom Domain, Supporting Entity, Assign Later) drives consumption tracking against the subscription and cannot change after records exist except by purging all records or a support case. Business ID Format is alphanumeric (3-character uppercase prefix, 14-24 characters) or numeric (3-digit prefix, 15-24 digits) and is immutable once records exist. Data Domain Tags are informational and editable any time. Refines [L-MDM-056](../mdm/L-MDM-056.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
