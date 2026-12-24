---
type: "IDMC Lesson"
title: "After saving cleaning rules, MDM applies the old ones for about a minute"
description: "Right after an enrichment or rule change some MDM servers still used the previous version, and records that arrived then were stored uncleaned."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-144"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# After saving cleaning rules, MDM applies the old ones for about a minute

Right after an enrichment or rule change some MDM servers still used the previous version, and records that arrived then were stored uncleaned. They are not cleaned later ([L-MDM-098](../mdm/L-MDM-098.md)). Send a test record until it comes back clean, then load.

# Evidence

Test records stored with the old and the new rules within about a minute of a save (2026-12-23)[^evidence]

[^evidence]: Field evidence
