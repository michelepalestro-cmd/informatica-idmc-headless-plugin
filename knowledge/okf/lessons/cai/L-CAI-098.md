---
type: "IDMC Lesson"
title: "Publishing CAI over REST is an undocumented bypass, and a 403 on asset/publish means there is no API"
description: "The first headless publishes were framed as a bypass around the broken designer."
tags: ["cai", "wall", "403"]
x-idmc-id: "L-CAI-098"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
status: "deprecated"
superseded_by: "/lessons/cai/L-CAI-001.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Publishing CAI over REST is an undocumented bypass, and a 403 on asset/publish means there is no API

The first headless publishes were framed as a bypass around the broken designer. The vendor Invoke guide documents `asset/v1/publish` and `/unpublish` as supported bulk resources; the 403 came from `asset/publish` (no `/v1/`) on the pod base host. Was believed 2026-07-06 to 2026-07-25; overturned by [L-CAI-001](../cai/L-CAI-001.md).

# Evidence

framing in July notes; corrected from the vendor PDF (2026-07-25)[^evidence]

[^evidence]: Field evidence
