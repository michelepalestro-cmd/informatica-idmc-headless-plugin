---
type: "IDMC Lesson"
title: "Measure precision per match class on hand-checked clusters before any auto-merge: one 0.90 threshold hid classes from 100 % down to 2.5 %"
description: "A probabilistic duplicate model's review queue at a 0.90 threshold was 76.7 % precise overall (33 of 43 clusters), but that average mixed very different classes: cross-source pairs with an exactly equal street name were…"
tags: ["mdm", "pattern"]
x-idmc-id: "L-MDM-121"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measure precision per match class on hand-checked clusters before any auto-merge: one 0.90 threshold hid classes from 100 % down to 2.5 %

A probabilistic duplicate model's review queue at a 0.90 threshold was 76.7 % precise overall (33 of 43 clusters), but that average mixed very different classes: cross-source pairs with an exactly equal street name were 31 of 31 true, fuzzy-name pairs were 2 of 12, and pairs inside one source system were 4 of 157 (2.5 %). Split the candidates into classes (cross-source vs same-source, exact vs fuzzy key parts), hand-check a random sample of each, and auto-merge only a class whose measured precision clears the bar (here 98 %). Note the sample bound: 31 of 31 only proves about 90 % at 95 % confidence (rule of three), so a small perfect sample is still not a licence to auto-merge. Everything else stays a review queue.

# Evidence

a production mastering build: 200 clusters hand-checked from a region-wide probabilistic run, 2026-10[^evidence]

[^evidence]: Field evidence
