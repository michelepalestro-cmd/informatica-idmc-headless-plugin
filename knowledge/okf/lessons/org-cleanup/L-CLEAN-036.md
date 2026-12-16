---
type: "IDMC Lesson"
title: "Some cleaned-up objects regenerate: the sample mock connections and the DQ capability schedules"
description: "Three 'Sample ..."
tags: ["org-cleanup", "gotcha"]
x-idmc-id: "L-CLEAN-036"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Some cleaned-up objects regenerate: the sample mock connections and the DQ capability schedules

Three 'Sample ... Connection' MockConnector connections on the hosted runtime reappeared about 25 minutes after a delete, when a database-ingestion CDC task was created. The `DQ_Capability_Schedule_{Daily,Weekly,Monthly}_<epoch>` schedules ('Auto generated schedule for existing Rule Templates') are created by catalog data-quality automation, and they came back after a delete once DQ scoring was enabled on a catalog source. Classify both as platform-generated: keep them, or switch the feature off first. Don't put them on a delete list.

# Evidence

connections recreated within 25 min of the delete; schedules recreated when DQ automation was enabled two days later[^evidence]

[^evidence]: Field evidence
