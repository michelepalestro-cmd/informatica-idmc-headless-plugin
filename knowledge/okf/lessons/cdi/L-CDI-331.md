---
type: "IDMC Lesson"
title: "PostgreSQL truncate before load works only through the writer attribute TruncateTable = YES"
description: "On a PostgreSQL target the writer ignores the mapping's `WriteOptions.truncate`; the writer attribute `TruncateTable` (display name \"Truncate target\") set to `YES` truncates, and the session log shows `TRUNCATE \"<schema…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-331"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL truncate before load works only through the writer attribute TruncateTable = YES

On a PostgreSQL target the writer ignores the mapping's `WriteOptions.truncate`; the writer attribute `TruncateTable` (display name "Truncate target") set to `YES` truncates, and the session log shows `TRUNCATE "<schema>"."<table>"`. The value must be `YES`: `true` is rejected and falls back to NO. The mapping generator writes it for `truncate: true` (lint warns TGT_PG_TRUNCATE). This explains the earlier conflicting reports about PostgreSQL truncate ([L-CDI-194](../cdi/L-CDI-194.md), [L-CONN-032](../connections/L-CONN-032.md)), which concerned the flag, not the writer attribute. A truncating posting table is still a wipe risk ([L-CDI-169](../cdi/L-CDI-169.md)).

# Evidence

Generated mapping run on a scratch PostgreSQL schema: session log TRUNCATE line, table emptied before load (2026-10-03, toolkit/mapgen/docs/PROBES.md)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-194](../cdi/L-CDI-194.md)
