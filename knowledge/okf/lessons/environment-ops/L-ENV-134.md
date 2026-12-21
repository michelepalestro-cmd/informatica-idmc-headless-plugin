---
type: "IDMC Lesson"
title: "A GCP project id is permanent and shows inside IDMC: pick a neutral warehouse project before building a customer-facing demo, because moving later needs a billing admin"
description: "The warehouse project id appears in the IDMC BigQuery connection, in CDGC asset paths and lineage, and in service-account e-mails, and GCP project ids cannot be renamed."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-134"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A GCP project id is permanent and shows inside IDMC: pick a neutral warehouse project before building a customer-facing demo, because moving later needs a billing admin

The warehouse project id appears in the IDMC BigQuery connection, in CDGC asset paths and lineage, and in service-account e-mails, and GCP project ids cannot be renamed. Relabeling dashboards does not reach those places. Moving to a new neutral project means recreating datasets, connections and CDC targets and rescanning the catalog (about 1-2 h), and creating the project is not enough: an org admin could create it, but linking billing needs a billing-account admin, so the new project stayed empty and the move was dropped. Decide the project id, and get billing linked, before the first connection is made.

# Evidence

new project created but the billing link was refused without billing-account admin rights; move abandoned, demo stayed in the original project with relabeled BI only (2026-10-08)[^evidence]

[^evidence]: Field evidence
