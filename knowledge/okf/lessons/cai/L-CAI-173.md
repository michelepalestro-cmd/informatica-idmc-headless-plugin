---
type: "IDMC Lesson"
title: "CAI repository naming per asset type: EntryId suffix and PublishedContributionId pattern"
description: "Every CAI repository item carries `<types1:EntryId>` = `<id>-gt-<n>-<timestamp>::<suffix>` and, once published, `<types1:PublishedContributionId>`."
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-173"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI repository naming per asset type: EntryId suffix and PublishedContributionId pattern

Every CAI repository item carries `<types1:EntryId>` = `<id>-gt-<n>-<timestamp>::<suffix>` and, once published, `<types1:PublishedContributionId>`. Observed pairs: process `::pd.xml` / `project:/spi.<Name>/<Name>.pd.xml`; guide `::gt.xml` / `project:/sf.<Name>/<Name>.xml`; app connection `::conn.xml` / `project:/rt.connection/<Name>/<Name>.conn.xml`; service connector `::svc.xml` / `project:/rt.connector/<Name_with_underscores>/<Name_with_underscores>_svcDef.xml` (hyphens become underscores); taskflow `::tf.xml` / `project:/tf.<Name>/<Name>.tf.xml`; process object `::po.xml` with no contribution id (process objects are never published). Use this table when synthesizing or renaming any CAI asset, not only processes. Refines [L-CAI-017](../cai/L-CAI-017.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
