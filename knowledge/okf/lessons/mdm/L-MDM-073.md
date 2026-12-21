---
type: "IDMC Lesson"
title: "The operational app often keeps its own copy of the match key: change it with the pipeline, or it keeps denying and flagging the people you split"
description: "Besides the batch mapping and the real-time view, the application that captures sign-ups often computes the same person key itself and stores it on the customer and subscription rows, where it drives business rules (a o…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-073"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The operational app often keeps its own copy of the match key: change it with the pipeline, or it keeps denying and flagging the people you split

Besides the batch mapping and the real-time view, the application that captures sign-ups often computes the same person key itself and stores it on the customer and subscription rows, where it drives business rules (a one-active-subscription-per-person guard, a staff duplicate worklist) rather than the golden table. A pipeline-only fix leaves those rules on the old key: the split people still collide at registration time (a false 'deny' event per registration) and still appear as a duplicate pair to staff, while every dashboard looks right. Search the application code and the stored key column for the key's definition, mirror the new rule exactly (same token rules, same fallback), update every parser of the key format (a two-part length check silently disables the guard once the key has three parts), then backfill the stored keys from a backup copy.

# Evidence

after the batch and real-time fix the app still stored the old key for both people of the split pair; the new customer's registration wrote a one-per-person 'deny' event; 1 such pair and 6 denies in 7 days[^evidence]

[^evidence]: Field evidence
