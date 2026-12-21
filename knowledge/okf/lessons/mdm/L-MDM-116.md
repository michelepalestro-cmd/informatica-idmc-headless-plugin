---
type: "IDMC Lesson"
title: "Anonymize a master record's history (preview): POST .../entity-history/<be>/anonymize, 204"
description: "`POST <mdmHost>/business-entity/public/api/v1/entity-history/<be>/anonymize` with `{\"sourceSystem\":\"<src>\",\"sourcePKey\":\"<pk>\",\"fields\":{\"firstName\":\"XXX\",\"lastName\":\"XXX\"},\"redoAnonymizedBefore\":<epoch ms>}` replaces t…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-116"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anonymize a master record's history (preview): POST .../entity-history/<be>/anonymize, 204

`POST <mdmHost>/business-entity/public/api/v1/entity-history/<be>/anonymize` with `{"sourceSystem":"<src>","sourcePKey":"<pk>","fields":{"firstName":"XXX","lastName":"XXX"},"redoAnonymizedBefore":<epoch ms>}` replaces that source record's values in the master's history and returns 204; `redoAnonymizedBefore` re-anonymizes history written before the timestamp. Preview since the May 2025 release, so not for production. Use it alongside the record delete in right-to-be-forgotten runs, because deleting the record leaves history intact.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
