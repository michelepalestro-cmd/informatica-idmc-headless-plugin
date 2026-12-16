---
type: "IDMC Lesson"
title: "The Marketplace provisioning chain end to end"
description: "Delivery Format + Delivery Method > Delivery Template (an Automatic template grants access with no manual task) > a Delivery Target per data collection > an Order, which fulfils (COMPLETE) and grants the consumer access…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-097"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Marketplace provisioning chain end to end

Delivery Format + Delivery Method > Delivery Template (an Automatic template grants access with no manual task) > a Delivery Target per data collection > an Order, which fulfils (COMPLETE) and grants the consumer access (AVAILABLE). Orders placed before any delivery target exists stay PENDING and do not recover, so create targets first. Approval and access-key verbs on orders (approve, PATCH, DELETE) returned 405.

# Evidence

Order COMPLETE with access AVAILABLE; earlier orders stuck PENDING[^evidence]

[^evidence]: Field evidence
