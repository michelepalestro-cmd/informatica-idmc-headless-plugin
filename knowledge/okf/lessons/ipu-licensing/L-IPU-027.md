---
type: "IDMC Lesson"
title: "The Administrator Metering console shows usage; reporting is not instant"
description: "Usage is tracked automatically in the product: the Administrator Metering console shows consumption, administrators can set consumption threshold alerts, and usage is measured monthly."
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-027"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Administrator Metering console shows usage; reporting is not instant

Usage is tracked automatically in the product: the Administrator Metering console shows consumption, administrators can set consumption threshold alerts, and usage is measured monthly. Row-metered pushdown (SQL ELT, PowerCenter pushdown) is visible within about 15 minutes of job completion; several inventory-style meters (catalog, governance, scanner) are counted per day. Billing periods need not align with calendar months (a period can end mid-month), so read `BillingPeriodStart`/`BillingPeriodEnd` rather than the calendar.

# Evidence

Documented (Measurement Guide, pricing pages)[^evidence]

[^evidence]: Field evidence
