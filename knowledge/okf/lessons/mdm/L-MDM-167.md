---
type: "IDMC Lesson"
title: "The Reprocess Master Data job recalculates winners after a survivorship change; cleaning is still not redone"
description: "Define and run a Reprocess Master Data job after changing source ranking or survivorship rules: it recalculates the trust scores of active and deleted master records from the current configuration, so a full re-ingest m…"
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-167"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-12-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Reprocess Master Data job recalculates winners after a survivorship change; cleaning is still not redone

Define and run a Reprocess Master Data job after changing source ranking or survivorship rules: it recalculates the trust scores of active and deleted master records from the current configuration, so a full re-ingest may not be needed for a ranking change. Nothing found says that it reruns cleaning on records that are already in. Try it on a marked test copy and compare the winners before relying on it. Refines [L-MDM-098](../mdm/L-MDM-098.md).

# Evidence

Vendor webinar slides, Business 360 Console part 2, slide 52 (January 2025) [doc]; not tried in an org[^evidence]

[^evidence]: Field evidence
