---
type: "IDMC Lesson"
title: "Percent-encode a business ID before reading a record"
description: "A business ID holding '#' answers 404 on the record API unless it is encoded (%23): the record exists."
tags: ["mdm", "gotcha", "404"]
x-idmc-id: "L-MDM-152"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Percent-encode a business ID before reading a record

A business ID holding '#' answers 404 on the record API unless it is encoded (%23): the record exists.

# Evidence

same record 404 raw, 200 encoded (2026-12-24)[^evidence]

[^evidence]: Field evidence
