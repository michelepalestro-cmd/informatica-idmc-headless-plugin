---
type: "IDMC Lesson"
title: "About ten IDMC capabilities are licence-blocked and must be purchased"
description: "DBMI, native CDQ, the MDM SaaS runtime, API Manager/Portal, DAM, Data Prep, Data Validation, CAI Process Server and more were treated as purchases because the login `products[]` listed only Integration Cloud and guessed…"
tags: ["ipu-licensing", "wall", "404"]
x-idmc-id: "L-IPU-049"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
status: "deprecated"
superseded_by: "/lessons/ipu-licensing/L-IPU-031.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# About ten IDMC capabilities are licence-blocked and must be purchased

DBMI, native CDQ, the MDM SaaS runtime, API Manager/Portal, DAM, Data Prep, Data Validation, CAI Process Server and more were treated as purchases because the login `products[]` listed only Integration Cloud and guessed REST paths returned 404 (a July 5 probe also read 404s for Metering, DBMI, DAM and CLAIRE GPT as honest licence labels). Engine, privilege and object ground truth showed them entitled; the real walls were UI-only authoring steps and wrong hosts (DBMI answers on `<pod>-ing`). Was believed 2026-07-04 to 2026-07-06; overturned by [L-IPU-031](../ipu-licensing/L-IPU-031.md).

# Evidence

Live engine and privilege re-verification (2026-07-06)[^evidence]

[^evidence]: Field evidence
