---
type: "IDMC Lesson"
title: "A live SaaS mirror for BI is the batch read-back UNION the CAI upserts newer than the read-back"
description: "When CAI writes records to a SaaS application in real time and a CDI task reads the SaaS objects back into the warehouse in batch, a BI reconciliation ('is this record in the SaaS app?') built only on the read-back tabl…"
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-113"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A live SaaS mirror for BI is the batch read-back UNION the CAI upserts newer than the read-back

When CAI writes records to a SaaS application in real time and a CDI task reads the SaaS objects back into the warehouse in batch, a BI reconciliation ('is this record in the SaaS app?') built only on the read-back table flags every record created since the last read-back as missing, and all new records once batch stops (for example at the job cap). Build the BI view as the read-back rows UNION the successful upserts from your own CAI decision log (CAI runs are not in the activity log, [L-CAI-041](../cai/L-CAI-041.md)) that are newer than the read-back's watermark, deduplicated on the SaaS record id or the natural key. New records then appear within the CAI round trip plus the view's own latency, and the SaaS count ties out with the real-time path.

# Evidence

A read-back-only check grew from 1 to 12 false 'only in the warehouse' rows although CAI had created each SaaS record 2-3 s after it was entered; the union view showed +1 per CAI-synced record within about 25 s[^evidence]

[^evidence]: Field evidence
