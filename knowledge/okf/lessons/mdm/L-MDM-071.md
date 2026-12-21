---
type: "IDMC Lesson"
title: "Attribute spend to the golden customer through the match key, never by the raw email on the transaction"
description: "Lifetime-value or top-customer lists built by joining payments to customers on the transaction's email undercount everyone whose payments sit under a merged duplicate's email, and drop payments whose source row carries…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-071"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Attribute spend to the golden customer through the match key, never by the raw email on the transaction

Lifetime-value or top-customer lists built by joining payments to customers on the transaction's email undercount everyone whose payments sit under a merged duplicate's email, and drop payments whose source row carries no email at all (reservation payments often reference only the booking). Credit each payment to the customer on its booking, order or subscription first, then map every sign-up email to its golden customer via the same person key the golden table uses, and aggregate by golden id. Two lists computed both ways looked like a 'unique customers vs accounts' definitional difference; it was an attribution bug (one customer: 1,111 vs 1,369).

# Evidence

top 10 identical to the golden-keyed LTV view after the fix; rows without email 221 to 61[^evidence]

[^evidence]: Field evidence
