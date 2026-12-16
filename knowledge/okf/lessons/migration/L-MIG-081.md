---
type: "IDMC Lesson"
title: "Rename a data profile through the profiling service, not FRS: GET the full profile, change name and description, PUT it back"
description: "A data profile keeps its own name and description in the profiling service (`GET https://<pod>-dqprofile.<domain>.informaticacloud.com/profiling-service/api/v1/profile/<id>`), which is what profile-list scripts read."
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-081"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rename a data profile through the profiling service, not FRS: GET the full profile, change name and description, PUT it back

A data profile keeps its own name and description in the profiling service (`GET https://<pod>-dqprofile.<domain>.informaticacloud.com/profiling-service/api/v1/profile/<id>`), which is what profile-list scripts read. `PUT .../profile/<id>` with the complete GET body and only `name` and `description` changed answers 200 and updates both the profiling service and the FRS document (Explore) at once; profileableFields and source.rules stay as they were because the full body is sent (an omitted field would be ignored, not removed). Scripts that look profiles up by exact name need the new name or an alias.

# Evidence

3 profiles renamed: service name, FRS name and description read back equal; field and rule counts unchanged (13/4 and the others)[^evidence]

[^evidence]: Field evidence
