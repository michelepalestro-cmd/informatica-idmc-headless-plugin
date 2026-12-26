---
type: "IDMC Lesson"
title: "Documented match limits: 10,000 candidates per record, 1,000 members per master after the first run, 25 match models"
description: "Matching compares source records, not masters, and a pair that meets one declarative rule is not checked against the next."
tags: ["mdm", "fact"]
x-idmc-id: "L-MDM-168"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-12-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Documented match limits: 10,000 candidates per record, 1,000 members per master after the first run, 25 match models

Matching compares source records, not masters, and a pair that meets one declarative rule is not checked against the next. By default up to 10,000 candidates are used; after the first match and merge a master can have at most 1,000 members; at most 25 match models can be created. Match only, merge only and reset match are separate job choices, so the pairs can be read before anything is merged. Keep an ingress job at 25 to 50 million records and a source key at 255 characters or fewer. A shared placeholder key can reach these limits ([L-MDM-142](../mdm/L-MDM-142.md)).

# Evidence

Vendor webinar slides, Business 360 Console part 2, slides 14, 17, 30 and 49 (January 2025) [doc]; check in your org[^evidence]

[^evidence]: Field evidence
