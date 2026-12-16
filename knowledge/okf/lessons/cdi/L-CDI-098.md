---
type: "IDMC Lesson"
title: "Land a second schema into its own dataset; run large cross-cloud full reloads daily"
description: "When adding tables from a second schema whose names collide with tables already landed, land them into their own dataset (or with a prefix) using `<schema>/TABLE/<table>`."
tags: ["cdi", "decision"]
x-idmc-id: "L-CDI-098"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Land a second schema into its own dataset; run large cross-cloud full reloads daily

When adding tables from a second schema whose names collide with tables already landed, land them into their own dataset (or with a prefix) using `<schema>/TABLE/<table>`. Full reloads of large tables across clouds cost egress on every run, so give them a daily schedule rather than an hourly lane unless a consumer needs fresher data.

# Evidence

first run SUCCESS (127,694 / 75,071 / 36,836 rows); about 240k rows per full reload[^evidence]

[^evidence]: Field evidence
