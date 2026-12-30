---
type: "IDMC Lesson"
title: "SCD Type 2 in seven steps, with a fixed-order change hash"
description: "1."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-107"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SCD Type 2 in seven steps, with a fixed-order change hash

1. Read the increment by run id, not by date. 2. Look up the dimension `WHERE IS_CURRENT = TRUE` (surrogate key, stored hash, start date). 3. `NEW_HASH = MD5(<attributes in a fixed order>)`, never including a load timestamp, and never reordering the fields. 4. Filter `ISNULL(LKP_SK) OR NEW_HASH != LKP_RECORD_HASH`. 5. Route NEW vs CHANGED. 6. Update the old version (`EFF_END_DATE = ADD_TO_DATE($$LOAD_DATE, 'DD', -1)`, `IS_CURRENT = FALSE`). 7. Insert the new version (`EFF_START_DATE = $$LOAD_DATE`, `IS_CURRENT = TRUE`, `RECORD_HASH`, the run id). Make expire-then-insert atomic.

# Evidence

Documented, not live-proven: a third-party reference implementation; not live-probed[^evidence]

[^evidence]: Field evidence
